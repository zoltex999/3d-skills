import sys,os,re,math,subprocess,ctypes as C,numpy as np,cv2,cairocffi as cairo
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from common import *
cv2.setNumThreads(1)
P_=project();F_=P_["film"];OUT=os.path.join(P_["root"],"out");TMP=os.path.join(OUT,"tmp");os.makedirs(TMP,exist_ok=True)
FM=sys.argv[1];LS=FM=="4x3";K=float(sys.argv[4]) if len(sys.argv)>4 else .75
BW,BH=(1920,1440) if LS else (1440,1920);W,H=int(BW*K),int(BH*K);MG=110 if LS else 100;N=570
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5));rgb=lambda c:[q/255 for q in c];PX=lambda a,b:a if LS else b
BG,AC,INK=[hx(F_["colors"][k]) for k in("background","accent","ink")]
lib=C.CDLL(os.path.join(HERE,"raster.so"));fp=lambda a:a.ctypes.data_as(C.POINTER(C.c_float));f32=lambda x:np.ascontiguousarray(x,np.float32)
class Cam(C.Structure):
    _fields_=[(n,C.c_float*3) for n in("eye","F","X","U")]+[("h",C.c_float)]+[(n,C.c_float*3) for n in("L","Lx","Ly","R")]+[("clip",C.c_float),("smr",C.c_float),("ink",C.c_float*3)]
def tess(P,K,m):
    out=[];ok=[]
    while len(P):
        e=np.stack([np.linalg.norm(P[:,(i+1)%3]-P[:,i],axis=1) for i in range(3)],1);i=e.argmax(1);s=e.max(1)>m
        out.append(P[~s]);ok.append(K[~s]);P=P[s];K=K[s];i=i[s];r=np.arange(len(P));a,b,c=P[r,i],P[r,(i+1)%3],P[r,(i+2)%3];h=(a+b)/2
        P=np.concatenate([np.stack([a,h,c],1),np.stack([h,b,c],1)]);K=np.r_[K,K]
    return np.concatenate(out),np.concatenate(ok)
def bake(occ,P,N,k=128):
    occ=f32(occ);cen=P.mean(1,keepdims=True);Q=f32((P+(cen-P)*.03).reshape(-1,3));M=f32(np.repeat(N,3,0));o=np.zeros(len(Q),np.float32);lib.bake(fp(occ),len(occ),fp(Q),fp(M),len(Q),k,fp(o));return o.reshape(-1,3)
def model(name,ms):
    key=abs(hash(tuple(round(float(m.volume),3) for m in ms)+tuple(ms[0].bounds.ravel().round(3))))%10**9;fn=f"{TMP}/{name}-{key}.npz"
    if os.path.exists(fn):return dict(np.load(fn))
    P=np.concatenate([m.triangles for m in ms]).astype(float);K_=np.concatenate([np.full(len(m.faces),i) for i,m in enumerate(ms)])
    c=(P.reshape(-1,3).min(0)+P.reshape(-1,3).max(0))/2;s=62/np.linalg.norm(P.reshape(-1,3)-c,axis=1).max();P=(P-c)*s
    ar=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1);g=ar>1e-7;P=P[g];K_=K_[g];T,k=tess(P,K_,1.6);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(n,axis=1);g=l>1e-9;T,k,n=T[g],k[g],n[g]/l[g][:,None]
    A1=bake(P,T,n);A0=np.zeros_like(A1)
    for q in range(len(ms)):A0[k==q]=bake(P[K_==q],T[k==q],n[k==q])
    v=T.reshape(-1,3);D=np.random.default_rng(1).normal(size=(500,3));hull=np.unique(v[(D@v.T).argmax(1)],axis=0)
    d=dict(P=f32(T),N=f32(n),K=k,A1=f32(A1),A0=f32(A0),c=c,s=s,raw=f32(P),hull=hull);tmp=f"{fn[:-4]}.{os.getpid()}.npz";np.savez(tmp,**d);os.replace(tmp,fn);return d
L=parts(P_);n_=len(L);M=model("asm",[m for _,m in L]);bed=P_.get("bed",[256,256,256]);side=math.sqrt(sum(np.prod(to_bed(q,m).extents[:2]) for q,m in L)*1.5);side=max([side]+[max(to_bed(q,m).extents[:2]) for q,m in L])
Q=model("bed",[m for _,m in pack([to_bed(q,m) for q,m in L],[side,1e9])])
for m in(M,Q):m["C"]=f32(np.array([lin(q["color"],.82) for q,_ in L])[m["K"]])
EX=np.array([q.get("explode",[0,0,0]) for q,_ in L],float)*M["s"];ZM=M["raw"][...,2].min();ZQ=Q["raw"][...,2]
c01=lambda x:min(1,max(0,x));eo=lambda x,p=4:1-(1-c01(x))**p;ei=lambda x,p=3:c01(x)**p
def io(x):x=c01(x);return 4*x**3 if x<.5 else 1-(2-2*x)**3/2
def spr(t,w=.55,d=.16):return 1 if t>60 else (0 if t<=0 else 1-math.exp(-d*t)*math.cos(w*t))
nz=lambda a:np.asarray(a,float)/np.linalg.norm(a)
def cam(az,el,at=(0,0,0),half=80,dist=299,roll=0,clip=1e9,smr=95):
    a,e=math.radians(az),math.radians(el);d=np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)]);eye=np.array(at,float)-d*dist
    X=nz(np.cross(d,[0,0,1]));U=np.cross(X,d);r=math.radians(roll);X,U=X*math.cos(r)+U*math.sin(r),U*math.cos(r)-X*math.sin(r)
    b=math.radians(az-18);ro=lambda v:np.array([v[0]*math.cos(b)+v[1]*math.sin(b),v[1]*math.cos(b)-v[0]*math.sin(b),v[2]]);Lt=nz(ro([-.45,-.62,.95]));Lx=nz(np.cross(Lt,[0,0,1]));c=Cam()
    g=dict(eye=eye,F=d,X=X,U=U,L=Lt,Lx=Lx,Ly=np.cross(Lx,Lt),R=nz(ro([.9,.25,.25])))
    for n,q in g.items():setattr(c,n,(C.c_float*3)(*q))
    c.h=half*H/W/dist;c.clip=clip;c.smr=smr;c.ink=(C.c_float*3)(*rgb(AC));return c,dict(g,h=c.h)
def proj(c,P):
    q=np.asarray(P,float)-c["eye"];d=q@c["F"];s=H/(2*c["h"]);return np.stack([W/2+q@c["X"]/d*s,H/2-q@c["U"]/d*s],-1)
def fit(hull,az,el,y0,y1,w,sweep=(0,),dist=299):
    lo=np.array([1e9]*2);hi=-lo
    for a in sweep:
        g=cam(az+a,el,dist=dist)[1];q=hull-g["eye"];d=q@g["F"];p=np.stack([q@g["X"]/d,q@g["U"]/d],1);lo=np.minimum(lo,p.min(0));hi=np.maximum(hi,p.max(0))
    h=max(max(-lo[0],hi[0])/(w*W/H),(hi[1]-lo[1])/2/((y1-y0)/2)/2);s=(hi[1]+lo[1])/2-h*(1-(y0+y1));return dict(at=(0,0,s*dist/math.cos(math.radians(el))),half=h*dist*W/H,dist=dist)
def split(hull):return np.concatenate([hull+e for e in np.vstack([EX,[0,0,0]])]) if EX.any() else hull
el0=F_.get("elevation",16);az0=F_.get("azimuth",24);SW=(-20,-10,0,10,20)
R1=fit(M["hull"],az0,el0,*PX((.27,.95),(.30,.86)),PX(.84,.86),SW);R2=fit(split(M["hull"]),az0+30,el0+8,*PX((.31,.96),(.24,.90)),.88,(-16,0,16));R3=fit(M["hull"],az0,el0,*PX((.27,.87),(.30,.84)),PX(.84,.86),(-8,0,8));R4=fit(Q["hull"],22,33,*PX((.33,.95),(.27,.92)),.86,(-6,8,20),360)
def closeups():
    if F_.get("closeups"):return [(tuple((np.array(q["at"])-M["c"])*M["s"]),q["az"],q["el"],q.get("size",70)*M["s"]/2) for q in F_["closeups"]]
    o=[]
    for d,az,el in(((-1,-.6,.7),50,20),((1,-.6,-.6),-46,16),((.7,-.8,.9),-10,52),((-1,.2,-.8),70,9)):
        v=M["hull"][(M["hull"]@np.array(d)).argmax()];o.append((tuple(v*.82),az,el,25))
    return o
CU=closeups()
def pose(f):
    Z=np.zeros((n_,3))
    if 60<=f<120:
        i=int((f-60)//15);u=eo((f-60-15*i)/15,2.2);at,az,el,h=CU[i%len(CU)];s=1 if i%2 else -1;return M,dict(az=az+s*(13-26*u),el=el+3*u,at=at,half=h*PX(1,.78),dist=190),Z,None
    if 120<=f<300:
        t=f-120;s=eo(t/46,5);m=io((f-204)/30);r=io((f-243)/26);az=az0-6+t*.13-560*(1-s)+34*m-46*r;g={k:(np.array(R1[k])*(1-m)+np.array(R2[k])*m) for k in("at","half","dist")};snap=[240+15*j/max(1,n_-2) if n_>2 else 247 for j in range(n_)]
        k=sum(math.exp(-.28*(f-c))*math.sin(1.5*(f-c)) for c in(240,255) if f>=c and n_>1);pull=spr(f-212,.32,.17);j=np.array([0 if f<212 else pull if f<c-7 else 1-ei((f-c+7)/7,2.6) for c in snap])
        return M,dict(az=az,el=el0+30*(1-s)+8*m-4*r+k,at=g["at"]+np.array([0,0,k*.8]),half=float(g["half"])*(1+3*(1-s))+k,dist=299,roll=-26*(1-s)+k*.7),EX*j[:,None],None
    if 300<=f<390:
        t=f-300;lo,hi=ZQ.min(),ZQ.max();return Q,dict(R4,az=16+t*.2+16*(1-eo(t/22,3)),el=34-t*.05,clip=lo+(hi-lo)*(.01+1.01*c01((t-3)/57)**1.15),smr=95),Z,None
    if f>=440:
        t=f-450
        if t<15:lift=190*(1-ei((t+10)/25,2))
        else:q=t-15;lift=52*(q/11)*(1-q/11) if q<11 else 12*((q-11)/6)*(1-(q-11)/6) if q<17 else 0
        az=az0-235*(1-eo((t+10)/52,3))-6*(1-io((t-30)/88));a=R3["at"];return M,dict(R3,az=az,el=el0,at=(0,0,a[2]-lift)),Z,ZM-.05-lift
def shot(m,c,off,acc,wt):
    P=m["P"];A=m["A1"]
    if off.any():P=f32(P+off[m["K"]][:,None,:]);t=min(1,np.linalg.norm(off,axis=1).max()/18);A=f32(A+(m["A0"]-A)*t)
    b=np.empty((H*2,W*2,4),np.float32);lib.render(fp(P),fp(m["N"]),fp(m["C"]),fp(A),len(P),C.byref(c),W*2,H*2,fp(b));lib.down(fp(b),W,H,2,fp(acc),C.c_float(wt))
def obj(f):
    p=pose(f)
    if p is None:return None
    m,q,off,gz=p;n=1;p2=pose(f+.48)
    if p2 and m is M:n=int(np.clip(max(np.abs(proj(cam(**q)[1],M["hull"])-proj(cam(**p2[1])[1],M["hull"])).max()/(5*K),np.abs(p2[2]-off).max()),1,12))
    acc=np.zeros((H,W,4),np.float32)
    for i in range(n):g=pose(f+.48*i/n);shot(m,cam(**g[1])[0],g[2],acc,1/n)
    return acc,q,gz
def shadow(q,gz):
    c=cam(**q)[1];L=c["L"];R=M["raw"];P=R-L*((R[...,2:]-gz)/L[2]);S=512;k=S/340;uv=np.round((P[...,:2]*k+S/2)*16).astype(np.int32);hi=np.zeros((S,S),np.uint8);lo=hi.copy()
    for a,l in zip(uv,R[...,2].max(1)<gz+16):
        cv2.fillConvexPoly(hi,a,255,cv2.LINE_AA,4)
        if l:cv2.fillConvexPoly(lo,a,255,cv2.LINE_AA,4)
    d=max(0,ZM-gz);g=(cv2.GaussianBlur(hi,(0,0),(5+d*.15)*k).astype(np.float32)*.13+cv2.GaussianBlur(lo,(0,0),(1.8+d*.2)*k)*.12)*math.exp(-d/55)
    X=np.array([[-1,-1],[1,-1],[1,1],[-1,1]])*90.;return cv2.warpPerspective(g,cv2.getPerspectiveTransform((X*k+S/2).astype(np.float32),proj(c,np.c_[X,np.full(4,gz)]).astype(np.float32)),(W,H))/255
class Font:
    def __init__(s,f):s.t=TTFont(os.path.join(HERE,f));s.gs=s.t.getGlyphSet();s.cm=s.t.getBestCmap();s.u=s.t["head"].unitsPerEm;s.c={};s.hm=s.t["hmtx"];s.cap=max(p[1] for q in s.con("H") for o,a in q for p in a)/s.u
    def w(s,t):return sum(s.hm[s.cm.get(ord(c),".notdef")][0] for c in t)/s.u
    def con(s,ch):
        if ch not in s.c:
            p=DecomposingRecordingPen(s.gs);s.gs[s.cm.get(ord(ch),".notdef")].draw(p);o=[]
            for op,a in p.value:
                if op=="moveTo":o.append([])
                o[-1].append((op,a))
            s.c[ch]=o
        return s.c[ch]
    def draw(s,x,ch,sz,only=None):
        k=sz/s.u;x.save();x.scale(k,-k)
        for i,q in enumerate(s.con(ch)):
            if only is not None and i not in only:continue
            for op,a in q:
                if op=="moveTo":x.move_to(*a[0]);cur=a[0]
                elif op=="lineTo":x.line_to(*a[0]);cur=a[0]
                elif op=="curveTo":x.curve_to(*a[0],*a[1],*a[2]);cur=a[2]
                elif op=="qCurveTo":
                    pts=list(a)
                    for j in range(len(pts)-1):
                        c=pts[j];e=pts[j+1] if j==len(pts)-2 else((c[0]+pts[j+1][0])/2,(c[1]+pts[j+1][1])/2);x.curve_to(cur[0]+2/3*(c[0]-cur[0]),cur[1]+2/3*(c[1]-cur[1]),e[0]+2/3*(c[0]-e[0]),e[1]+2/3*(c[1]-e[1]),*e);cur=e
                else:x.close_path()
        x.restore()
D=Font("display.ttf");A=Font("text.ttf")
def text(x,t,px,base,sz,col,f,t0,t1=None,font=None,stag=1.3,dur=16,rot=None):
    font=font or D;h=sz*1.25;x.save();x.rectangle(-99,base-sz*.95,BW+200,h) if rot is None else x.rectangle(-99,0,BW+200,BH);x.clip()
    for i,ch in enumerate(t):
        if ch==" ":continue
        y=(1-eo((f-t0-i*stag)/dur,5))*h
        if t1 is not None:y-=ei((f-t1-i*.5)/8)*h
        x.save();x.translate(px+font.w(t[:i])*sz,base+y)
        if rot:w=font.w(ch)*sz;x.translate(w/2,-sz*.36);x.rotate(math.radians(rot(i)));x.translate(-w/2,sz*.36)
        font.draw(x,ch,sz);x.set_source_rgb(*rgb(col));x.fill();x.restore()
    x.restore()
TL=[" ".join(F_["title"])] if LS else F_["title"];TS=min((BW-2*MG)/max(D.w(t) for t in TL),PX(260,300))
def title(x,f,t0,t1=None):
    i=0
    for j,t in enumerate(TL):text(x,t,MG,110+D.cap*TS+j*TS*(D.cap+.14),TS,INK,f,t0+i*1.3,t1);i+=len(t)
def count(v,u):
    m=re.fullmatch(r"(\d+) ?h ?(\d+)",v)
    if m:q=round((int(m[1])*60+int(m[2]))*u);return f"{q//60} h {q%60:02d}"
    return re.sub(r"\d+(\.\d+)?",lambda m:(f"{float(m[0])*u:.{len(m[1])-1}f}" if m[1] else str(round(int(m[0])*u))),v)
def frame(f):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);x=cairo.Context(s);x.scale(K,K);bg=BG
    if 60<=f<75 or 390<=f<450:bg=AC
    elif 75<=f<90 or 105<=f<120 or 300<=f<390:bg=INK
    x.set_source_rgb(*rgb(bg));x.paint()
    if f<60:
        t=F_.get("kicker","Introducing");t=t if "i" in t else t+".";sz=min(BW*PX(.74,.82)/D.w(t),PX(420,320));px=(BW-D.w(t)*sz)/2;b=BH/2+sz*.33;text(x,t,px,b,sz,INK,f,4,None,D,1.4,18);ch="i" if "i" in t else ".";i=t.rindex(ch) if ch=="." else t.index(ch)
        cs=D.con(ch);d=int(np.argmax([np.mean([p[1] for o,a in q for p in a]) for q in cs]));V=np.array([p for o,a in cs[d] for p in a],float);cx,cy=(V.min(0)+V.max(0))/2*sz/D.u;y=(1-eo((f-4-i*1.4)/18,5))*sz*1.25;g=1+260*ei((f-41)/18,4);pop=1+.35*math.exp(-.3*(f-30))*math.sin((f-30)*.9) if f>=30 else 1
        x.save();x.rectangle(-99,b-sz*.95 if f<41 else -99,BW+200,sz*1.25 if f<41 else BH+200);x.clip();x.translate(px+D.w(t[:i])*sz+cx,b+y-cy);x.scale(g*pop,g*pop);x.translate(-cx,cy);D.draw(x,ch,sz,[d]);x.set_source_rgb(*rgb(AC if f>=30 else INK));x.fill();x.restore()
    if 120<=f<222:title(x,f,128,206)
    a,b=F_["claims"];s2=min((BW-2*MG)/max(D.w(a),D.w(b)),PX(300,260));y2=110+D.cap*s2
    if 214<=f<264:text(x,a,MG,y2,s2,INK,f,215,250,stag=.9,dur=13)
    if 255<=f<300:text(x,b,MG,y2,s2,INK,f,257,None,stag=.7,dur=13)
    if 300<=f<390:
        u=eo((f-302)/58,2.2);(v1,l1),(v2,l2)=F_["facts"];gap=90;sz=min((BW-2*MG-gap)/(D.w(v1)+D.w(v2)),PX(218,170));y=110+D.cap*sz;rx=BW-MG-D.w(v2)*sz;ls=PX(50,48)
        text(x,count(v1,u),MG,y,sz,BG,f,300,None,stag=0,dur=10);text(x,count(v2,u),rx,y,sz,BG,f,303,None,stag=0,dur=10);text(x,l1,MG,y+ls*1.6,ls,BG,f,306,None,A,.5,12);text(x,l2,min(rx,BW-MG-A.w(l2)*ls),y+ls*1.6,ls,BG,f,309,None,A,.5,12)
    if 390<=f<450:
        ws=F_["tagline"];sz=min((BW-2*MG)/max(D.w(w) for w in ws)*PX(.93,1),(BH-2*MG)/(len(ws)*1.06));lh=sz*1.06;y0=(BH-lh*(len(ws)-1)-D.cap*sz)/2+D.cap*sz;an=[-15,19,-11,23,-20,13,-17,21,16,-12,18]
        for i,w in enumerate(ws):
            if f>=390+7.5*i:text(x,w,MG,y0+i*lh,sz,INK,f+4,390+7.5*i,None,stag=0,dur=9,rot=(lambda j:an[j%11]*(1-spr(f-419-j*.4,.75,.3))) if i==len(ws)-1 else None)
        if f>=440:h=BH*eo((f-440)/10,3);x.rectangle(0,BH-h,BW,h);x.set_source_rgb(*rgb(BG));x.fill()
    if f>=450:
        title(x,f,464);a,b=F_["footer"];ss=PX(50,54)
        if LS and (A.w(a)+A.w(b))*ss<BW-2*MG-80:text(x,a,MG,1345,ss,INK,f,484,None,A,.4,14);text(x,b,BW-MG-A.w(b)*ss,1345,ss,INK,f,490,None,A,.4,14)
        else:text(x,a,MG,BH-160,ss,INK,f,484,None,A,.4,14);text(x,b,MG,BH-92,ss,INK,f,490,None,A,.4,14)
    s.flush();im=np.frombuffer(s.get_data(),np.uint8).reshape(H,s.get_stride()//4,4)[:,:W,:3];r=obj(f)
    if r is None:return im.copy()
    o,q,gz=r;im=im.astype(np.float32)
    if gz is not None and f>=450:im*=1-shadow(q,gz)[...,None]*np.array([.9,.85,.78],np.float32)
    return np.clip(im*(1-o[...,3:])+o[...,2::-1]*255+.5,0,255).astype(np.uint8)
if __name__=="__main__":
    slug=P_["slug"]
    if sys.argv[2]=="sheet":
        fs=[int(q) for q in sys.argv[3].split(",")];I=[cv2.resize(frame(f),None,fx=PX(480,330)/W,fy=PX(480,330)/W,interpolation=cv2.INTER_AREA) for f in fs];n=PX(4,6)
        while len(I)%n:I.append(I[0]*0)
        cv2.imwrite(f"{OUT}/board-film-{FM}.png",np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
    elif sys.argv[2]=="cover":cv2.imwrite(f"{OUT}/{slug}-cover-{FM}.png",frame(569))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=f"{TMP}/{FM}_{a:03d}.mp4";t=o[:-4]+".part.mp4"
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-threads","1","-crf","17","-preset","veryfast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",t],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f).tobytes())
        p.stdin.close()
        if p.wait():sys.exit(1)
        os.replace(t,o)
