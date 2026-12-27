import sys,os,itertools,numpy as np,trimesh,manifold3d as mf
from common import *
P=project(sys.argv[1] if len(sys.argv)>1 else "project.json");L=parts(P);bed=P.get("bed",[256,256,256]);bad=0;O=os.path.join(P["root"],"out/print");os.makedirs(O,exist_ok=True)
def say(ok,t):
    global bad;bad+=not ok;print("ok  " if ok else "FAIL",t)
def thick(m,n=700):
    pt,fi=trimesh.sample.sample_surface(m,n,seed=1);d=-m.face_normals[fi];o=pt+d*1e-3;T=m.triangles;e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];r=np.full(n,np.inf)
    for i in range(n):
        p=np.cross(d[i],e2);D=(e1*p).sum(1);D[abs(D)<1e-12]=np.inf;s=o[i]-T[:,0];u=(s*p).sum(1)/D;q=np.cross(s,e1);v=(q@d[i])/D;t=(e2*q).sum(1)/D;h=(u>=0)&(v>=0)&(u+v<=1)&(t>1e-3)
        if h.any():r[i]=t[h].min()
    return np.percentile(r,2)
beds=[]
for q,m in L:
    n=q["name"];say(m.is_watertight and m.is_winding_consistent and m.volume>0,f"{n}: closed mesh, {m.volume/1000:.1f} cm3");say(m.body_count==1,f"{n}: {m.body_count} body")
    b=to_bed(q,m);beds.append(b);e=b.extents;say(all(e[i]<=bed[i] for i in range(3)),f"{n}: {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm on the bed")
    N=b.face_normals;z=b.triangles[...,2].max(1);A=b.area_faces;foot=A[(z<.05)&(N[:,2]<-.99)].sum();over=A[(N[:,2]<-.72)&(z>.05)].sum()
    say(foot>=max(30,.02*e[0]*e[1]),f"{n}: {foot:.0f} mm2 touching the bed");print("info",f"{n}: {over:.0f} mm2 steeper than 45 degrees (bridge it, chamfer it, or turn the part)")
    t=thick(m);say(t>=.8,f"{n}: thinnest wall about {t:.2f} mm")
    b.export(f"{O}/{n}.stl")
man=[mf.Manifold(mf.Mesh64(np.asarray(m.vertices,np.float64),np.asarray(m.faces,np.uint64))) for _,m in L]
for i,j in itertools.combinations(range(len(L)),2):
    v=(man[i]^man[j]).volume();say(v<.5,f"{L[i][0]['name']} / {L[j][0]['name']}: overlap {v:.2f} mm3")
pk=pack(beds,bed);k=max(a for a,_ in pk)+1
for i in range(k):
    s=trimesh.Scene()
    for (q,_),(a,m) in zip(L,pk):
        if a==i:s.add_geometry(m,node_name=q["name"],geom_name=q["name"])
    s.export(f"{O}/{P['slug']}-plate-{i+1}.3mf")
s=trimesh.Scene()
for q,m in L:
    m=m.copy();m.visual=trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(baseColorFactor=lin(q["color"])+[1.],roughnessFactor=.55,metallicFactor=0.));m.apply_scale(.001);m.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2,[1,0,0]));s.add_geometry(m,geom_name=q["name"])
s.export(f"{P['root']}/out/{P['slug']}.glb")
a=trimesh.util.concatenate([m for _,m in L]).extents;print("info",f"assembled {a[0]:.0f} x {a[1]:.0f} x {a[2]:.0f} mm, {k} plate(s)");print("PASS" if not bad else f"{bad} PROBLEM(S)");sys.exit(bad>0)
