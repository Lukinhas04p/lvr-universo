#include<bits/stdc++.h>
using namespace std;
constexpr double tau=M_PI*2;struct P{double x,y,z;}; struct T{P a,b,c;int col;};vector<T> mesh;
int light(int v,double l){int c=0;for(int i:{0,8,16})c|=min(255,int(((v>>i)&255)*l))<<i;return c;}
void ring(double x,double y,double z,double h,double r,double R,int n,int c,double phase=0){
 auto p=[&](int i,double d,double k){double t=i*tau/n+phase;return P{x+d*cos(t),y+d*sin(t),z+k};};
 for(int i=0;i<n;i++){P a=p(i,r,0),b=p(i+1,r,0),d=p(i,R,h),e=p(i+1,R,h);int v=light(c,h==0?1:.73+.34*cos((i+.5)*tau/n+phase+2.4));mesh.push_back({a,b,e,v});mesh.push_back({a,e,d,v});}
}
int gold=0xeeb45e,iv=0xffdfa5,blue=0x264877;
void tower(double x,double y,double z,double r,double h){
 auto s=[&](double a,double b,double c,double d,int col){ring(x,y,z+a,b,r*c,r*d,12,col);};
 s(0,h,1,1,iv);s(h-.25*r,.25*r,1,1.16,gold);s(h,.42*r,1.16,1.16,iv);s(h+.42*r,.14*r,1.22,1.22,gold);s(h+.56*r,2.25*r,1.25,.15,blue);s(h+2.81*r,.87*r,.16,0,gold);
 for(int j=0;j<10;j++){double a=j*tau/10;ring(x+r*cos(a),y+r*sin(a),z+h-1.2*r,.65*r,.09*r,.085*r,5,0x232334);}
}
void scene(){
 ring(0,0,-4,4,51,51,128,0x213148);ring(0,0,-4,.55,51.1,51.1,128,gold);ring(0,0,-.45,.5,51.1,51.1,128,gold);ring(0,0,0,0,51,0,128,0x277684);
 for(int i=0;i<120;i++)ring(49.6*cos(i*tau/120),49.6*sin(i*tau/120),0,.3,.16,.16,5,gold);
 ring(0,0,0,1,43,43,128,0xb2773b);ring(0,0,1,0,43,0,128,0x97714c);
 for(int i=0;i<2;i++){double r=i?17:42;ring(0,0,1,i?7:4,r,r,96,iv);ring(0,0,i?8:5,0,r,r-1,96,gold);for(int j=0;j<192;j++){double a=j*tau/192;if(j%(i?24:12)==0)tower(r*cos(a),r*sin(a),1,i?1.85:1.44,i?9:5.3);else ring(r*cos(a),r*sin(a),i?8:5,.62,.52,.52,4,iv,a);}}
 srand(39);
 for(double r=19.6;r<41;r+=3){int N=2*r;for(int j=0;j<N;j++){double a=tau*j/N;if(abs(sin(a*2))<.1)continue;double x=r*cos(a),y=r*sin(a),h=1.7+rand()%35*.1;
 ring(x,y,1,h,1.8,1.8,4,iv,a+.785);ring(x,y,1+h,1.9,2,0,4,rand()%5?0xbc4923:blue,a+.785);}}
 ring(0,0,1,7,17,17,64,iv);ring(0,0,8,0,17,0,64,0xb18a64);
 tower(0,0,8,5,17);for(int i=0;i<8;i++){double a=tau*i/8;tower(9*cos(a),9*sin(a),8,3,i%2?10:14);}
}
constexpr int W=1920,H=1080;float depth[H][W];unsigned char pix[H][W][3];
int main(){scene();for(int f=0;f<240;f++){
 double t=f/239.,a=t*tau,co=cos(a),si=sin(a),b=.52+.18*cos(a+1),s=13.6+1.1*sin(a)+1*pow(t,12);
 auto project=[&](P p){double x=p.x*co-p.y*si,y=p.y*co+p.x*si;return P{960+s*x,648+s*(y*sin(b)-p.z*cos(b)),p.z*sin(b)+y*cos(b)};};
 memset(pix,0,sizeof pix);fill(&depth[0][0],&depth[0][0]+W*H,-1e5);
 for(auto &m:mesh){P A=project(m.a),B=project(m.b),C=project(m.c);double u=B.x-A.x,v=B.y-A.y,w=C.x-A.x,h=C.y-A.y,d=u*h-w*v;if(abs(d)<.001)continue;
 int l=max(0,int(min({A.x,B.x,C.x}))),r=min(W-1,int(max({A.x,B.x,C.x}))),k=max(0,int(min({A.y,B.y,C.y}))),q=min(H-1,int(max({A.y,B.y,C.y})));
 for(int j=k;j<=q;j++)for(int i=l;i<=r;i++){double x=i-A.x,y=j-A.y,e=(x*h-y*w)/d,g=(y*u-x*v)/d;if(e<0||g<0||e+g>1)continue;float z=A.z+e*(B.z-A.z)+g*(C.z-A.z);if(z<=depth[j][i])continue;depth[j][i]=z;for(int c=0;c<3;c++)pix[j][i][c]=m.col>>(8*c);}}
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){auto p=pix[j][i];if(depth[j][i]<-900){double x=i-960,y=j-570,r=hypot(x,y*1.46),L=max(.12,1.2-r/1200);bool line=abs(r-880)<1||abs(r-864)<2||abs(r-834)<1||abs(remainder(atan2(y*1.46,x),tau/32))<.0009; p[0]=24+42*L;p[1]=11+28*L+24*line;p[2]=9+15*L+60*line;}else if(j&&i&&(depth[j][i]-depth[j-1][i]>1.3||depth[j][i]-depth[j][i-1]>1.3))for(int c=0;c<3;c++)p[c]=p[c]*.32;}
 fwrite(pix,1,sizeof pix,stdout);
}}
