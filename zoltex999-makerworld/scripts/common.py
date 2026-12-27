import json,os,math,numpy as np,trimesh
HERE=os.path.dirname(os.path.abspath(__file__))
def project(path="project.json"):
    p=json.load(open(path));p["root"]=os.path.dirname(os.path.abspath(path));return p
def mesh(root,f):
    m=trimesh.load(os.path.join(root,f),force="mesh");m.merge_vertices(merge_tex=True,merge_norm=True);return m
def placed(q,m):
    if not("turn" in q or "move" in q):return q,m
    c=m.bounds.mean(0);R=trimesh.transformations.euler_matrix(*[math.radians(a) for a in q.get("turn",[0,0,0])],"sxyz");m=m.copy();m.apply_translation(-c);m.apply_transform(R);m.apply_translation(c+np.array(q.get("move",[0,0,0]),float))
    return dict(q,up=(R[:3,:3]@np.array(q.get("up",[0,0,1]),float)).tolist()),m
def parts(p):return [placed(q,mesh(p["root"],q["file"])) for q in p["parts"]]
def lin(h,k=1.):return [k*(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92) for c in(int(h[i:i+2],16) for i in(1,3,5))]
def to_bed(q,m):
    m=m.copy();m.apply_transform(trimesh.geometry.align_vectors(q.get("up",[0,0,1]),[0,0,1]));m.apply_translation([0,0,-m.bounds[0][2]]);return m
def pack(ms,bed,gap=6):
    todo=sorted(range(len(ms)),key=lambda i:-np.ptp(ms[i].bounds[:,1]));pos=[None]*len(ms);x=y=row=plate=0
    for i in todo:
        w,d=np.ptp(ms[i].bounds[:,0]),np.ptp(ms[i].bounds[:,1])
        if x and x+w>bed[0]:x=0;y+=row+gap;row=0
        if y and y+d>bed[1]:plate+=1;x=y=row=0
        pos[i]=(plate,x-ms[i].bounds[0][0],y-ms[i].bounds[0][1]);x+=w+gap;row=max(row,d)
    out=[]
    for m,(k,a,b) in zip(ms,pos):m=m.copy();m.apply_translation([a,b,0]);out.append((k,m))
    return out
