#include<bits/stdc++.h>
using namespace std;
struct V{float x,y,z;
 V operator-(V b){return {x-b.x,y-b.y,z-b.z};}
 V cross(V a){return {y*a.z-z*a.y,z*a.x-x*a.z,x*a.y-y*a.x};}
 float len(){return sqrtf(x*x+y*y+z*z);}
};
struct M{float a[16];V operator*(V v){auto l=[&](int k){return a[k]*v.x+a[k+1]*v.y+a[k+2]*v.z+a[k+3];};return {l(0),l(4),l(8)};}};
struct PT{V v;float ob;};struct Face{int a,b,c,m;};
const int W=1600,H=900,N=W*H;
float Z[N];int C[N],I[N];unsigned char rgb[N*3];
int colors[][6]={{0x10101d,0x242238,0x474251,0x686475,0xe0ae87,0xffdfae},{0x151425,0x343246,0x645f70,0xafa2a1,0xf4c397,0xfff6d0},{0x29121d,0x562627,0x95542b,0xd69245,0xf8bf64,0xffdfa9},{0x230922,0x500d2b,0x980e2e,0xc61b34,0xf23935,0xff7544},{0x090918,0x110f21,0x1d1b2e,0x2d2938,0x524055,0xad6350},{0x180e1d,0x341626,0x572b29,0x793a28,0xaf6844,0xffb875},{0x060613,0x060613,0x060613,0x060613,0x060613,0x060613},{0x865e54,0xaf816b,0xcfae92,0xffdda0,0xffecbe,0xfff5ca},{0x530d20,0x871026,0xc3172b,0xed191d,0xff4e16,0xffecaa}};
unsigned char fg[N*4]; int main(int argc,char**argv){
 ifstream file("geo.bin",ios::binary);auto get=[&](auto*p,int n){file.read((char*)p,n*sizeof(*p));};int h[5];get(h,5);auto [nv,nf,no,nc,frames]=h;
 vector<PT>p(nv);vector<Face>f(nf);vector<V>v(nv),cloth(nc);vector<M>mat(no);M cam;
 get(p.data(),nv);get(f.data(),nf);
 for(int k=1;k<=frames;k++){
 float sc;get(cloth.data(),nc);get(mat.data(),no);get(&cam,1);get(&sc,1);
 if(argc>1 && !any_of(argv+1,argv+argc,[&](char*x){return atoi(x)==k;}))continue;
 float s=W/sc;
 for(int j=0;j<nv;j++){
 V t=cam*(mat[int(p[j].ob)]*(j<nc?cloth[j]:p[j].v));v[j]={800+s*t.x,450-s*t.y,t.z*s};
 }
 fill(Z,Z+N,-1e6);fill(I,I+N,-1);
 for(auto [a,b,c,m]:f){
 V A=v[a],B=v[b],D=v[c],l=B-A,r=D-A,n=l.cross(r);float d=n.z;
 if(fabs(d)<.01)continue;
 float g=(n.z<0?-1:1)/n.len(),x=n.x*g,y=n.y*g,z=n.z*g;
 float lit=-.58*x+.68*y+.43*z;
 int tone=lit<-.27?0:lit<.04?1:lit<.46?2:lit<.82?3:4;
 if(z<.27&&x<0)tone=5;else if(x>.5&&z<.42)tone=3;
 if(m<3&&fabs(lit-.73)<.044)tone=5;
 int color=colors[m][tone],id=int(p[a].ob);
 for(int j=max(0,(int)min({A.y,B.y,D.y}));j<=min(H-1,(int)max({A.y,B.y,D.y}));j++){
 for(int i=max(0,(int)min({A.x,B.x,D.x}));i<=min(W-1,(int)max({A.x,B.x,D.x}));i++){
 float u=((i-A.x)*r.y-(j-A.y)*r.x)/d,w=((j-A.y)*l.x-(i-A.x)*l.y)/d;
 if(u<-.0001||w<-.0001||u+w>1.0001)continue;
 int at=i+j*W;float depth=A.z+l.z*u+r.z*w;
 if(depth>Z[at]){Z[at]=depth;I[at]=id;C[at]=color;}
 }}
 }
 int ground=int(450-s*(cam*V{0,0,0}).y);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
 int i=y*W+x;float dx=(x-800.f)/s,dy=(y-ground)/s;int col=C[i];int dots=((x+y)%7<3&&(x-y+2100)%7<3);
 if(I[i]<0){
 col=0xeee2cc;
 if((x-800)*(x-800)+(y-438)*(y-438)<313*313)col=0xe94b38;
 if(y>=ground-38)col=0xe1cdb6;
 if(abs(y-ground+38)<2)col=0x36223a;
 if(dx*dx+dy*dy*44<.26)col=0x887078;
 if(dx*dx+dy*dy*49<.126)col=0x392a40;
 if(x>3&&x<W-4&&y>3&&y<H-4&&(I[i+3]>=0||I[i-3]>=0||I[i+W*3]>=0||I[i-3*W]>=0))col=0x130e20;
 }else if(x>1&&x<W-2&&y>1&&y<H-2){
 for(int j:{i+2,i-2,i+2*W,i-2*W})if(I[j]!=I[i]||fabs(Z[j]-Z[i])>21)col=0x100c1a;
 }
 int noise=((x*5371u+y*2467u)^(x*y*7351u))%9-4;
 int dim=(I[i]<0?((y<ground-38&&x+y>1200)?9:0):22)*dots;
 bool inside=I[i]>=0||col==0x130e20;
 for(int q=0;q<3;q++){
 int value=clamp(int((col>>(16-8*q))&255)+noise-dim,0,255);
 rgb[i*3+q]=value;
 fg[i*4+q]=clamp((int)(value*(q==0?1.01:q==1?.86:.84)+(q==2?9:0)),0,255);
 }
 fg[i*4+3]=inside?255:0;
 }
 if(getenv("ALFA"))fwrite(fg,1,N*4,stdout);else fwrite(rgb,1,N*3,stdout);
 }
}
