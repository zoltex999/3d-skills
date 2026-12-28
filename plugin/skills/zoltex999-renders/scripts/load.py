import sys,os,re,json,zipfile,argparse,math,numpy as np,trimesh,xml.etree.ElementTree as ET
a=argparse.ArgumentParser();a.add_argument("files",nargs="+");a.add_argument("--stand",default="0,0,0");a.add_argument("--scale",type=float,default=1);a.add_argument("--split",action="store_true");a.add_argument("--color",default="#8E9499");a.add_argument("--layer",type=float,default=.2);a=a.parse_args()
tag=lambda e:e.tag.split("}")[-1];UNIT=dict(micron=.001,millimeter=1,centimeter=10,inch=25.4,foot=304.8,meter=1000);notes=[]
def att(e,n):return next((v for k,v in e.attrib.items() if k.split("}")[-1]==n),None)
def mat(t):
    M=np.eye(4)
    if t:v=np.array([float(x) for x in t.split()]).reshape(4,3);M[:3]=v.T
    return M
def from_3mf(f):
    z=zipfile.ZipFile(f);docs={};pal={};names={};ext={};col=[];lay=None
    def doc(p):
        p=p.lstrip("/")
        if p not in docs:
            r=ET.fromstring(z.read(p));u=UNIT.get(r.get("unit","millimeter"),1);o={}
            for e in r.iter():
                if tag(e)=="basematerials":pal[p,e.get("id")]=[b.get("displaycolor") for b in e]
                elif tag(e)=="colorgroup":pal[p,e.get("id")]=[b.get("color") for b in e]
                elif tag(e)=="object":o[e.get("id")]=e
            docs[p]=(r,o,u)
        return docs[p]
    if "Metadata/project_settings.config" in z.namelist():
        c=json.loads(z.read("Metadata/project_settings.config"));col=c.get("filament_colour") or []
        try:lay=float(c.get("layer_height"))
        except(TypeError,ValueError):pass
    if "Metadata/model_settings.config" in z.namelist():
        for o in ET.fromstring(z.read("Metadata/model_settings.config")).iter("object"):
            g=lambda e,k:next((m.get("value") for m in e.findall("metadata") if m.get("key")==k),None);names[o.get("id")]=g(o,"name");ext[o.get("id"),None]=g(o,"extruder")
            for q in o.iter("part"):
                ext[o.get("id"),q.get("id")]=g(q,"extruder")
                if q.get("subtype","normal_part")!="normal_part":ext[o.get("id"),q.get("id")]="skip"
    main=next(n for n in z.namelist() if n.lower().endswith("3dmodel.model"));out=[]
    def walk(p,i,M,top,part,name):
        r,o,u=doc(p);e=o[i];name=names.get(i) or e.get("name") or name;ms=next((c for c in e if tag(c)=="mesh"),None)
        if ms is not None:
            if e.get("type","model")!="model" or ext.get((top,part or i))=="skip":return
            V=np.array([[float(v.get(k)) for k in "xyz"] for v in ms.iter() if tag(v)=="vertex"]);T=[t for t in ms.iter() if tag(t)=="triangle"];F=np.array([[int(t.get(k)) for k in("v1","v2","v3")] for t in T]);c=None
            if any(t.get("paint_color") for t in T):notes.append(f"{name}: painted colours in the file are not read, the part gets one colour")
            x=ext.get((top,part)) or ext.get((top,None))
            if x and x.isdigit() and 0<int(x)<=len(col):c=col[int(x)-1]
            elif e.get("pid") and (p,e.get("pid")) in pal:c=pal[p,e.get("pid")][int(e.get("pindex") or 0)]
            m=trimesh.Trimesh(V,F,process=True);m.apply_transform(M);m.apply_scale(u);out.append((name,m,c))
        for c in e.iter():
            if tag(c)=="component":q=att(c,"path");walk(q.lstrip("/") if q else p,c.get("objectid"),M@mat(c.get("transform")),top,part or c.get("objectid"),name)
    for b in doc(main)[0].iter():
        if tag(b)=="item" and b.get("printable")!="0":q=att(b,"path");walk(q.lstrip("/") if q else main,b.get("objectid"),mat(b.get("transform")),b.get("objectid"),None,None)
    if len(out)>1:notes.append("several parts, placed as on the print bed: check whether they need assembling")
    return out,lay
def srgb(v,e):
    v=float(v)/255
    if e in("glb","gltf"):v=12.92*v if v<=.0031308 else 1.055*v**(1/2.4)-.055
    return round(v*255)
def read(f):
    e=f.lower().rsplit(".",1)[-1];n=os.path.basename(f).rsplit(".",1)[0]
    if e=="3mf":return from_3mf(f)
    if e in("step","stp"):
        from build123d import import_step
        o=[]
        for i,s in enumerate(import_step(f).solids()):v,t=s.tessellate(.03,.2);o.append((f"{n}-{i+1}",trimesh.Trimesh([tuple(p) for p in v],t,process=True),None))
        return o,None
    s=trimesh.load(f)
    if isinstance(s,trimesh.Scene):
        o=[]
        for k in s.graph.nodes_geometry:
            M,g=s.graph[k];m=s.geometry[g].copy()
            if not isinstance(m,trimesh.Trimesh):continue
            m.apply_transform(M);c=getattr(getattr(m.visual,"material",None),"main_color",None)
            if e in("glb","gltf"):m.apply_scale(1000);m.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0]))
            o.append((str(g),m,None if c is None else "#%02X%02X%02X"%tuple(srgb(q,e) for q in c[:3])))
        return o,None
    return [(n,s,None)],None
G=[];lay=None
for f in a.files:g,l=read(f);G+=g;lay=lay or l
if a.split:G=[(f"{n}-{i+1}" if len(b)>1 else n,m,c) for n,s,c in G for b in[s.split(only_watertight=False)] for i,m in enumerate(b) if len(m.faces)>8]
if not G:sys.exit("no mesh found in the file")
R=trimesh.transformations.euler_matrix(*[math.radians(float(x)) for x in a.stand.split(",")],"sxyz");lo=np.full(3,1e18);hi=-lo
for _,m,_ in G:m.apply_scale(a.scale);m.apply_transform(R);lo=np.minimum(lo,m.bounds[0]);hi=np.maximum(hi,m.bounds[1])
os.makedirs("parts",exist_ok=True);P=[];used={}
for n,m,c in G:
    m.apply_translation([-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]]);n=re.sub(r"[^\w-]+","-",str(n or "part")).strip("-").lower()[:40] or "part";used[n]=used.get(n,0)+1;n+=f"-{used[n]}" if used[n]>1 else "";m.export(f"parts/{n}.stl")
    c=c[:7].upper() if c and re.match(r"#[0-9a-fA-F]{6}",c) else None;P.append(dict(name=n,file=f"parts/{n}.stl",color=c or a.color,up=[round(float(x),4) for x in R[:3,2]],layer=lay or a.layer));e=m.extents
    print(f"{n}: {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm, {len(m.faces)} triangles, {m.body_count} separate bod{'y' if m.body_count==1 else 'ies'}, colour {c or 'not in the file'}")
s=re.sub(r"[^\w-]+","-",os.path.basename(a.files[0]).rsplit(".",1)[0]).strip("-").lower();json.dump(dict(slug=s,parts=P,props=[],shots={}),open("project.json","w"),indent=1);e=hi-lo
print(f"whole: {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm")
if max(e)<5 or max(e)>1500:notes.append("unusual size: the unit may be wrong, try --scale 25.4 (inches), 10 (cm) or 1000 (m)")
for n in dict.fromkeys(notes):print("note",n)
