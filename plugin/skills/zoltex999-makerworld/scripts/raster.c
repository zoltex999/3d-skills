#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static inline V v(float a,float b,float c){V r={a,b,c};return r;}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}static inline V nrm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-20f));}
typedef struct{float lo[3],hi[3];int l,r,s,n;}Nd;static Nd*nd;static int nn;static int*ix;static const float*BT;static int ax;
static int cmp(const void*a,const void*b){const float*p=BT+9**(int*)a+ax,*q=BT+9**(int*)b+ax;float x=p[0]+p[3]+p[6],y=q[0]+q[3]+q[6];return x<y?-1:x>y;}
static int build(int s,int n){int i=nn++;Nd q;for(int k=0;k<3;k++){q.lo[k]=1e9;q.hi[k]=-1e9;for(int j=s;j<s+n;j++)for(int h=0;h<3;h++){float f=BT[9*ix[j]+3*h+k];if(f<q.lo[k])q.lo[k]=f;if(f>q.hi[k])q.hi[k]=f;}}
 q.s=s;q.n=n;q.l=q.r=-1;if(n>4){ax=0;for(int k=1;k<3;k++)if(q.hi[k]-q.lo[k]>q.hi[ax]-q.lo[ax])ax=k;qsort(ix+s,n,4,cmp);q.l=build(s,n/2);q.r=build(s+n/2,n-n/2);}nd[i]=q;return i;}
static int occ(V o,V d){int st[64],sp=0;st[sp++]=0;float O[3]={o.x,o.y,o.z},I[3]={1/(d.x+1e-9f),1/(d.y+1e-9f),1/(d.z+1e-9f)};
 while(sp){Nd*q=nd+st[--sp];float a=0,z=60;for(int k=0;k<3;k++){float p=(q->lo[k]-O[k])*I[k],r=(q->hi[k]-O[k])*I[k];if(p>r){float w=p;p=r;r=w;}if(p>a)a=p;if(r<z)z=r;}if(a>z+1e-3f)continue;if(q->l>=0){st[sp++]=q->l;st[sp++]=q->r;continue;}
 for(int j=q->s;j<q->s+q->n;j++){const float*g=BT+9*ix[j];V a=v(g[0],g[1],g[2]),e1=sub(v(g[3],g[4],g[5]),a),e2=sub(v(g[6],g[7],g[8]),a);V p=cr(d,e2);float D=dot(e1,p);if(fabsf(D)<1e-9f)continue;D=1/D;V s=sub(o,a);float u=dot(s,p)*D;if(u<0||u>1)continue;V w=cr(s,e1);float y=dot(d,w)*D;if(y<0||u+y>1)continue;float t=dot(e2,w)*D;if(t>.02f&&t<60)return 1;}}return 0;}
void bake(const float*T,int n,const float*P,const float*N,int m,int k,float*out){BT=T;nn=0;nd=malloc(sizeof(Nd)*(2*n+9));ix=malloc(4*n);for(int i=0;i<n;i++)ix[i]=i;build(0,n);
 for(int i=0;i<m;i++){V o=v(P[3*i],P[3*i+1],P[3*i+2]),nn=v(N[3*i],N[3*i+1],N[3*i+2]);o=add(o,mul(nn,.03f));V u=nrm(fabsf(nn.x)>.5f?cr(nn,v(0,1,0)):cr(nn,v(1,0,0))),w=cr(nn,u);int h=0;
  for(int s=0;s<k;s++){float r=(s+.5f)/k,a=2.399963f*s,q=sqrtf(r);V d=add(add(mul(u,q*cosf(a)),mul(w,q*sinf(a))),mul(nn,sqrtf(1-r)));h+=occ(o,d);}
  out[i]=1-(float)h/k;}}
#define SM 1536
static float sm[SM*SM];static float *zb;static size_t zn;
typedef struct{float eye[3],F[3],X[3],U[3],h,L[3],Lx[3],Ly[3],R[3];float clip,smr;float ink[3];}Cam;
static V A(const float*f){return v(f[0],f[1],f[2]);}
void render(const float*P,const float*N,const float*C,const float*ao,int n,const Cam*c,int W,int H,float*rgba){
 V L=A(c->L),Lx=A(c->Lx),Ly=A(c->Ly),E=A(c->eye),F=A(c->F),X=A(c->X),U=A(c->U),R=A(c->R);float ms=SM/(2*c->smr);
 for(int i=0;i<SM*SM;i++)sm[i]=-1e9;
 for(int j=0;j<n;j++){float x[3],y[3],z[3];for(int k=0;k<3;k++){V p=A(P+9*j+3*k);x[k]=dot(p,Lx)*ms+SM/2;y[k]=dot(p,Ly)*ms+SM/2;z[k]=dot(p,L);}
  float D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);if(fabsf(D)<1e-6f)continue;D=1/D;
  int x0=fmaxf(0,floorf(fminf(x[0],fminf(x[1],x[2])))),x1=fminf(SM-1,ceilf(fmaxf(x[0],fmaxf(x[1],x[2])))),y0=fmaxf(0,floorf(fminf(y[0],fminf(y[1],y[2])))),y1=fminf(SM-1,ceilf(fmaxf(y[0],fmaxf(y[1],y[2]))));
  for(int a=y0;a<=y1;a++)for(int b=x0;b<=x1;b++){float px=b+.5f,py=a+.5f,u=((px-x[0])*(y[2]-y[0])-(x[2]-x[0])*(py-y[0]))*D,w=((x[1]-x[0])*(py-y[0])-(px-x[0])*(y[1]-y[0]))*D;if(u<0||w<0||u+w>1)continue;float d=z[0]+u*(z[1]-z[0])+w*(z[2]-z[0]);if(d>sm[a*SM+b]){ if(c->clip<1e8f){V q=add(A(P+9*j),add(mul(sub(A(P+9*j+3),A(P+9*j)),u),mul(sub(A(P+9*j+6),A(P+9*j)),w)));if(q.z>c->clip)continue;}sm[a*SM+b]=d;}}}
 if(zn<(size_t)W*H){free(zb);zn=(size_t)W*H;zb=malloc(zn*4);}for(int i=0;i<W*H;i++)zb[i]=0;
 int*id=malloc(4*(size_t)W*H);memset(id,255,4*(size_t)W*H);float s=H/(2*c->h);
 for(int pass=0;pass<1;pass++)for(int j=0;j<n;j++){float x[3],y[3],z[3];int bad=0;for(int k=0;k<3;k++){V p=sub(A(P+9*j+3*k),E);float d=dot(p,F);if(d<1)bad=1;z[k]=1/d;x[k]=W*.5f+dot(p,X)*z[k]*s;y[k]=H*.5f-dot(p,U)*z[k]*s;}if(bad)continue;
  float D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);if(fabsf(D)<1e-6f)continue;D=1/D;
  int x0=fmaxf(0,floorf(fminf(x[0],fminf(x[1],x[2])))),x1=fminf(W-1,ceilf(fmaxf(x[0],fmaxf(x[1],x[2])))),y0=fmaxf(0,floorf(fminf(y[0],fminf(y[1],y[2])))),y1=fminf(H-1,ceilf(fmaxf(y[0],fmaxf(y[1],y[2]))));
  for(int a=y0;a<=y1;a++)for(int b=x0;b<=x1;b++){float px=b+.5f,py=a+.5f,u=((px-x[0])*(y[2]-y[0])-(x[2]-x[0])*(py-y[0]))*D,w=((x[1]-x[0])*(py-y[0])-(px-x[0])*(y[1]-y[0]))*D;if(u<0||w<0||u+w>1)continue;float d=z[0]+u*(z[1]-z[0])+w*(z[2]-z[0]);int i=a*W+b;if(d<=zb[i])continue;
   if(c->clip<1e8f){V q=add(E,mul(add(F,add(mul(X,(px-W*.5f)/s),mul(U,(H*.5f-py)/s))),1/d));if(q.z>c->clip)continue;}
   zb[i]=d;id[i]=j;}}
 static const float tx[12]={-.33,.44,-.7,.95,-.1,.18,-.85,.62,-.42,.75,-.2,.3},ty[12]={-.4,-.77,.02,.1,.9,-.2,-.5,.7,.75,-.3,-.95,.4};
 float sr=1.1f*ms;
 for(int a=0;a<H;a++)for(int b=0;b<W;b++){int i=a*W+b,j=id[i];float*o=rgba+4*i;if(j<0){o[0]=o[1]=o[2]=o[3]=0;continue;}
  V dir=add(F,add(mul(X,(b+.5f-W*.5f)/s),mul(U,(H*.5f-a-.5f)/s))),q=add(E,mul(dir,1/zb[i]));V n_=A(N+3*j),al=A(C+3*j);V vd=nrm(mul(dir,-1));
  if(dot(n_,vd)<0){ if(c->clip<1e8f){o[0]=c->ink[0];o[1]=c->ink[1];o[2]=c->ink[2];o[3]=1;continue;} n_=mul(n_,-1);}
  V p0=A(P+9*j),e1=sub(A(P+9*j+3),p0),e2=sub(A(P+9*j+6),p0),r=sub(q,p0);float d11=dot(e1,e1),d12=dot(e1,e2),d22=dot(e2,e2),r1=dot(r,e1),r2=dot(r,e2),de=d11*d22-d12*d12+1e-20f;float u=(d22*r1-d12*r2)/de,w=(d11*r2-d12*r1)/de;
  float o_=ao[3*j]*(1-u-w)+ao[3*j+1]*u+ao[3*j+2]*w;if(o_<0)o_=0;if(o_>1)o_=1;
  float nl=dot(n_,L),sh=0;if(nl>0){V qq=add(q,mul(n_,.35f));float sx=dot(qq,Lx)*ms+SM/2,sy=dot(qq,Ly)*ms+SM/2,sz=dot(qq,L)+.15f;for(int k=0;k<12;k++){int ix=sx+tx[k]*sr,iy=sy+ty[k]*sr;if(ix<0||iy<0||ix>=SM||iy>=SM||sm[iy*SM+ix]<=sz)sh+=1/12.f;}}else nl=0;
  float amb=o_*(.62f+.3f*n_.z+.16f*dot(n_,vd))+.10f*(1-o_);
  float rim=dot(n_,R);if(rim<0)rim=0;rim*=o_*.35f;
  V hv=nrm(add(L,vd));float hs=dot(n_,hv);hs=hs>0?powf(hs,38)*.10f*sh:0;float fr=1-dot(n_,vd);fr=fr*fr*fr*.05f*o_;
  float li=amb+nl*sh*.82f+rim;float col[3]={al.x*li+hs+fr,al.y*li+hs+fr,al.z*li+hs+fr};
  for(int k=0;k<3;k++){float z=col[k];z=z/(1+z*.12f);if(z>1)z=1;o[k]=powf(z,1/2.2f);}o[3]=1;}
 free(id);}
void down(const float*in,int W,int H,int S,float*acc,float wt){float k=wt/(S*S);for(int y=0;y<H*S;y++)for(int x=0;x<W*S;x++){const float*p=in+4*(y*(size_t)W*S+x);if(p[3]>0){float*q=acc+4*((y/S)*(size_t)W+x/S);for(int c=0;c<4;c++)q[c]+=p[c]*k;}}}
