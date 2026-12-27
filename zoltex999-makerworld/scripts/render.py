import sys,os,math,time,glob,bpy,mathutils as mu,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
ar=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:];shots=ar[0];prev="preview" in ar;W,H,SPP=(560,420,24) if prev else (1600,1200,56);TALL="tall" in ar;W,H=(H,W) if TALL else (W,H)
P=project();OUT=os.path.join(P["root"],"out");TMP=OUT+"/tmp";os.makedirs(TMP,exist_ok=True);K=.1;V=mu.Vector
L=parts(P);ASM=np.concatenate([m.vertices for _,m in L]);C0=(ASM.min(0)+ASM.max(0))/2;C0[2]=ASM[:,2].min();RAD=np.linalg.norm(ASM-(ASM.min(0)+ASM.max(0))/2,axis=1).max();S=RAD/60
sr=lambda h:lin(h)+[1]
class N:
    def __init__(s,n):s.m=bpy.data.materials.new(n);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes["Principled BSDF"]
    def n(s,t,**k):
        q=s.t.nodes.new("ShaderNode"+t)
        for a,v in k.items():setattr(q,a,v)
        return q
    def l(s,a,b):s.t.links.new(a,b)
    def math(s,op,a,b=None):
        q=s.n("Math",operation=op)
        for i,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:s.l(v,q.inputs[i])
        return q.outputs[0]
    def noise(s,sc,det,vec,dist=0):q=s.n("TexNoise");q.inputs["Scale"].default_value=sc;q.inputs["Detail"].default_value=det;q.inputs["Distortion"].default_value=dist;s.l(vec,q.inputs["Vector"]);return q.outputs[0]
    def bump(s,h,st,d,nr=None):
        u=s.n("Bump");u.inputs["Strength"].default_value=st;u.inputs["Distance"].default_value=d;s.l(h,u.inputs["Height"])
        if nr:s.l(nr,u.inputs["Normal"])
        s.l(u.outputs[0],s.b.inputs["Normal"])
    def ramp(s,f,a,b,p0=.3,p1=.7):r=s.n("ValToRGB");e=r.color_ramp.elements;e[0].position=p0;e[0].color=a;e[1].position=p1;e[1].color=b;s.l(f,r.inputs[0]);s.l(r.outputs[0],s.b.inputs["Base Color"])
    def bevel(s,r):v=s.n("Bevel");v.samples=2;v.inputs["Radius"].default_value=r*K;return v.outputs[0]
def plain(n,col,rough=.5,metal=0.,bev=.4):q=N(n);q.b.inputs["Base Color"].default_value=sr(col);q.b.inputs["Roughness"].default_value=rough;q.b.inputs["Metallic"].default_value=metal;q.l(q.bevel(bev),q.b.inputs["Normal"]);return q.m
def printed(n,col,lay,up,glow=False):
    q=N(n);b=q.b;b.inputs["Base Color"].default_value=sr(col);c=q.n("TexCoord").outputs["Object"];up=V(up).normalized();sd=V((up.y+up.z,up.z-up.x,-up.x-up.y))
    if sd.length<.1:sd=V((1,0,0)).cross(up)
    def dot(a,v):d=q.n("VectorMath",operation="DOT_PRODUCT");q.l(a,d.inputs[0]);d.inputs[1].default_value=v;return d.outputs["Value"]
    g=q.n("NewGeometry");vt=q.n("VectorTransform",vector_type="NORMAL",convert_from="WORLD",convert_to="OBJECT");q.l(g.outputs["True Normal"],vt.inputs[0]);flat=q.math("GREATER_THAN",q.math("ABSOLUTE",dot(vt.outputs[0],up)),.93);no=q.noise(.7,2,c);w=q.math("MULTIPLY",no,.012);y=dot(c,up)
    lh=q.math("ABSOLUTE",q.math("SINE",q.math("MULTIPLY",q.math("ADD",y,w),math.pi/(lay*K))));wn=q.n("TexWhiteNoise",noise_dimensions="1D");q.l(q.math("FLOOR",q.math("DIVIDE",y,lay*K)),wn.inputs["W"]);lh=q.math("ADD",q.math("MULTIPLY",lh,.8),q.math("MULTIPLY",wn.outputs[0],.55))
    dh=q.math("ABSOLUTE",q.math("SINE",q.math("MULTIPLY",q.math("ADD",dot(c,sd.normalized()),q.math("MULTIPLY",w,.4)),math.pi/(.42*K))));dh=q.math("MULTIPLY",q.math("POWER",dh,.5),.45);q.bump(q.math("ADD",q.math("MULTIPLY",dh,flat),q.math("MULTIPLY",lh,q.math("SUBTRACT",1.,flat))),.9,.17*K*lay/.2,q.bevel(.28));q.l(q.math("ADD",.4,q.math("MULTIPLY",no,.14)),b.inputs["Roughness"]);return q.m
def wood(a="#C79C6C",b="#7E5632"):
    q=N("wood");c=q.n("TexCoord").outputs["Object"]
    def mp(s):m=q.n("Mapping");m.inputs["Scale"].default_value=s;m.inputs["Rotation"].default_value[2]=.14;q.l(c,m.inputs[0]);return m.outputs[0]
    r=q.math("POWER",q.math("FRACT",q.math("MULTIPLY",q.noise(1.1,5,mp((.035,.55,1)),.9),9.)),1.6);f=q.noise(2.2,7,mp((.5,14,1)));q.ramp(q.math("ADD",q.math("MULTIPLY",r,.36),q.math("MULTIPLY",f,.62)),sr(a),sr(b),.22,.78);q.bump(f,.25,.02);q.l(q.math("ADD",.42,q.math("MULTIPLY",f,.2)),q.b.inputs["Roughness"]);return q.m
def plaster(col,rough=.72,dep=.012,k=.86):q=N("plaster");c=q.n("TexCoord").outputs["Object"];b=sr(col);q.ramp(q.noise(.35,8,c),[v*k for v in b[:3]]+[1],b);q.b.inputs["Roughness"].default_value=rough;q.bump(q.noise(26,6,c),.22,dep);return q.m
def cutmat(a="#23363A",b="#C9D3CF"):
    q=N("mat");c=q.n("TexCoord").outputs["Object"];s=q.n("SeparateXYZ");q.l(c,s.inputs[0]);x,y=s.outputs[0],s.outputs[1];n=q.noise(45,4,c);ln=lambda v,p,w:q.math("LESS_THAN",q.math("PINGPONG",v,p*K/2),w*K/2)
    g=q.math("MAXIMUM",q.math("MULTIPLY",q.math("MAXIMUM",ln(x,10,.22),ln(y,10,.22)),.38),q.math("MULTIPLY",q.math("MAXIMUM",ln(x,50,.55),ln(y,50,.55)),.8));g=q.math("MULTIPLY",g,q.math("ADD",.55,q.math("MULTIPLY",n,.7)));q.ramp(g,sr(a),sr(b),0,1);q.b.inputs["Roughness"].default_value=.62;q.bump(n,.35,.012);return q.m
def add(m,mat,M=None):
    v=m.vertices.copy()
    if M is not None:v=(np.c_[v,np.ones(len(v))]@M.T)[:,:3]
    me=bpy.data.meshes.new("m");me.from_pydata((np.asarray(m.vertices)*K).tolist(),[],np.asarray(m.faces).tolist());me.materials.append(mat);me.shade_smooth();me.set_sharp_from_angle(angle=math.radians(28));o=bpy.data.objects.new("o",me);bpy.context.scene.collection.objects.link(o)
    if M is not None:T=mu.Matrix(M.tolist());T.translation*=K;o.matrix_world=T
    return v
def plane(mat,z=0,rot=(0,0,0),loc=None,size=6000):bpy.ops.mesh.primitive_plane_add(size=size*K,location=V(loc or (0,0,z))*K,rotation=[math.radians(a) for a in rot]);bpy.context.object.data.materials.append(mat)
def area(loc,at,sx,sy,p,col=(1,1,1)):
    l=bpy.data.lights.new("a","AREA");l.shape="RECTANGLE";l.size=sx*S*K;l.size_y=sy*S*K;l.energy=p*30*S*S;l.color=col;o=bpy.data.objects.new("a",l);bpy.context.scene.collection.objects.link(o);o.location=V(loc)*S*K;o.rotation_euler=(V(at)-V(loc)).to_track_quat("-Z","Y").to_euler()
def sun(d,e,ang,col,window=True):
    l=bpy.data.lights.new("s","SUN");l.energy=e;l.angle=math.radians(ang);l.color=col;o=bpy.data.objects.new("s",l);bpy.context.scene.collection.objects.link(o);d=V(d).normalized();q=d.to_track_quat("Z","Y");o.rotation_euler=q.to_euler()
    if window:
        m=plain("black","#000000",1)
        for x,z,w,h in [(x,0,2.2,60) for x in(-15,-1,13)]+[(0,z,60,1.6) for z in(-14,2,18)]+[(0,60,200,60),(0,-52,200,60),(-60,0,86,200),(58,0,86,200)]:
            bpy.ops.mesh.primitive_plane_add(size=1);p=bpy.context.object;p.data.materials.append(m);p.scale=(w*S,h*S,1);p.rotation_euler=q.to_euler();p.location=(d*75+q@V((x+3,z+2,0)))*S;p.visible_camera=p.visible_glossy=p.visible_diffuse=p.visible_transmission=False
def world(name,st,rot):
    w=bpy.data.worlds.new("w");bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;b=t.nodes["Background"];f=glob.glob(os.path.join(bpy.utils.resource_path("LOCAL"),"datafiles/studiolights/world",name+".exr"));b.inputs[1].default_value=st
    if not f:b.inputs[0].default_value=(.8,.85,.9,1);return
    e=t.nodes.new("ShaderNodeTexEnvironment");e.image=bpy.data.images.load(f[0]);m=t.nodes.new("ShaderNodeMapping");m.inputs["Rotation"].default_value[2]=math.radians(rot);c=t.nodes.new("ShaderNodeTexCoord");t.links.new(c.outputs["Generated"],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs[0])
def camera(pts,az,el,lens,fill,fstop,focus=None,yc=.5):
    a,e=math.radians(az),math.radians(el);d=np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)]);X=np.array([math.cos(a),-math.sin(a),0]);U=np.cross(X,d);at=(pts.min(0)+pts.max(0))/2;dist=8*RAD;tw=18/lens;th=tw*H/W
    for _ in range(40):
        q=pts-(at-d*dist);z=q@d;x=q@X/z;y=q@U/z;at=at+X*(x.max()+x.min())/2*dist+U*(y.max()+y.min())/2*dist;dist*=max((x.max()-x.min())/2/tw,(y.max()-y.min())/2/th)/fill
    at=at-U*(1-2*yc)*th*dist;loc=at-d*dist;c=bpy.data.cameras.new("c");o=bpy.data.objects.new("c",c);sc=bpy.context.scene;sc.collection.objects.link(o);sc.camera=o;o.location=V(loc)*K;o.matrix_world=mu.Matrix.Translation(V(loc)*K)@mu.Matrix([X,U,-d]).transposed().to_4x4();c.lens=lens;c.sensor_width=36;c.sensor_fit="HORIZONTAL";c.clip_end=1e5;c.clip_start=.1
    f=np.array(focus) if focus is not None else pts[(pts@d).argmin()]*.35+at*.65;c.dof.use_dof=True;c.dof.focus_distance=float((f-loc)@d)*K;c.dof.aperture_fstop=fstop*K/3.4*60/max(60,RAD);c.dof.aperture_blades=7
def assembled(rot=0,props=False):
    t=trimesh.transformations;M=t.rotation_matrix(math.radians(rot),[0,0,1])@t.translation_matrix(-C0);v=[add(m,printed(q["name"],q["color"],q.get("layer",.2),q.get("up",[0,0,1])),M) for q,m in L]
    if props:v+=[add(mesh(P["root"],q["file"]),plain("p",q["color"],q.get("rough",.5),q.get("metal",0)),M) for q in P.get("props",[])]
    return np.concatenate(v),M
def base(s):return P.get("shots",{}).get(s,{}).get("from",s)
def scene(s):
    o=P.get("shots",{}).get(s,{});g=lambda k,d:o.get(k,d);s=base(s)
    if s=="A":
        v,_=assembled();plane(plaster(g("floor","#E3DACB")));world("studio",.35,40);sun((-1,-.35,.95),4,1.6,(1,.95,.88));area((260,-260,230),(0,0,0),260,200,16,(.85,.92,1));camera(v,g("az",28),g("el",20),g("lens",82),g("fill",.68),16,yc=.52);return .80
    if s=="B":
        bs=[to_bed(q,m) for q,m in L];side=max(math.sqrt(sum(np.prod(b.extents[:2]) for b in bs)*1.9),max(max(b.extents[:2]) for b in bs));pk=pack(bs,[side,1e9],14);c=trimesh.util.concatenate([m for _,m in pk]);c0=(c.bounds[0]+c.bounds[1])/2;v=[]
        for (q,_),(_,m) in zip(L,pk):m=m.copy();m.apply_translation([-c0[0],-c0[1],.02]);v.append(add(m,printed(q["name"],q["color"],q.get("layer",.2),[0,0,1])))
        plane(cutmat(g("floor","#23363A")));world("studio",.5,120);area((-240,210,260),(0,0,0),120,120,120,(1,.95,.88));area((250,-150,260),(0,0,0),260,200,18,(.86,.93,1));camera(np.concatenate(v),g("az",9),g("el",74),g("lens",66),g("fill",.76),14);return .62
    if s=="C":
        v,M=assembled();at=g("at",None);p=(M@np.r_[at,1])[:3] if at else v[(v@np.array([-1,-.7,.8])).argmax()]*.9;r=g("size",RAD*.55)/2;box=p+np.array([[a,b,c] for a in(-r,r) for b in(-r,r) for c in(-r,r)])*.6;plane(plaster(g("floor","#2A2D31"),.55));world("studio",.25,200);area((-190,-210,210),(-20,-10,0),60,90,95,(1,.94,.86));area((240,120,160),(0,0,0),180,180,34,(.84,.92,1));camera(box,g("az",42),g("el",22),g("lens",100),.9,10,p);return .66
    if s=="D":
        v,_=assembled(g("rot",0),True);plane(wood(*g("wood",["#C79C6C","#7E5632"])));plane(plaster(g("wall","#CFC9BE")),rot=(90,0,-4),loc=(0,v[:,1].max()+RAD*1.1,0));world("interior",.55,g("sky",60));area((-300,-120,260),(0,0,30),120,190,110,(1,.95,.88));area((280,-200,160),(0,0,30),200,240,16,(.85,.92,1));camera(v,g("az",27),g("el",15),g("lens",58),g("fill",.74),14,yc=.53);return .74
    v,_=assembled(g("rot",0),g("props",False));plane(plaster(g("floor","#3B3F45"),.38,.02,.7));plane(plaster(g("wall","#2B3340")),rot=(90,0,6),loc=(0,v[:,1].max()+RAD*1.6,0));world("night",.12,0);area((170,60,250),(0,0,0),34,34,75,(1,.72,.42));area((-300,-40,120),(0,0,20),40,240,34,(.45,.62,1));area((-60,-300,140),(0,0,20),200,120,5,(.8,.88,1));camera(v,g("az",-31),g("el",14),g("lens",74),g("fill",.68),12,yc=.54);return .42
def luma(f):i=bpy.data.images.load(f);a=np.array(i.pixels[:]).reshape(-1,4);bpy.data.images.remove(i);return np.percentile(a[:,:3]@np.array([.21,.72,.07]),96)
for s in shots:
    t=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;goal=scene(s);sc.render.engine="CYCLES";y=sc.cycles;y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.adaptive_min_samples=12;y.use_denoising=True;y.denoiser="OPENIMAGEDENOISE";y.max_bounces=4;y.diffuse_bounces=2;y.caustics_refractive=y.caustics_reflective=False;y.sample_clamp_indirect=6;r=sc.render;r.image_settings.file_format="PNG";sc.view_settings.view_transform="Khronos PBR Neutral";ev=0.;y.samples=16;r.resolution_x,r.resolution_y=(200,150) if W>H else (150,200);r.filepath=f"{TMP}/ev{s}.png"
    for _ in range(3):
        sc.view_settings.exposure=ev;bpy.ops.render.render(write_still=True);x=max(luma(r.filepath),.02);ev+=max(-2.,min(2.,2.2*math.log2(goal/x)))
    ev=min(ev,dict(A=1.,B=1.3,C=1.5,D=1.,E=2.9)[base(s)]);sc.view_settings.exposure=ev+P.get("shots",{}).get(s,{}).get("exposure",0);y.samples=SPP;r.resolution_x,r.resolution_y=W,H;r.filepath=f"{TMP}/shot-{s}.png" if prev else f"{OUT}/{P['slug']}-render-{ord(s)-64}{'-tall' if TALL else ''}.png";bpy.ops.render.render(write_still=True);print("shot",s,f"ev {ev:.2f}, {time.time()-t:.0f} s",flush=True)
if prev:
    import cv2
    I=[cv2.imread(f"{TMP}/shot-{s}.png") for s in shots]
    while len(I)%3:I.append(I[0]*0+255)
    cv2.imwrite(f"{OUT}/board-renders.png",np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]))
