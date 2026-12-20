const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('fs'),cv=createCanvas(1280,720),document={createElement:()=>createCanvas(1,1)};
(async()=>{let [town,market,hero,extras,cart]=await Promise.all(['02_Lugares/Pedra_Alta.png','02_Lugares/Portao.png','02_Lugares/Rua.png','01_Elenco/Feirantes.png','03_Gestos/Carroca.png'].map(a=>loadImage('../../'+a)))
let bg=hero
let c=cv.getContext('2d'),H=[],E=[],C=[],sin=Math.sin,cos=Math.cos;
function sprite(i,x,y,w,h){
let z=document.createElement('canvas');z.width=w;z.height=h;let q=z.getContext('2d');q.drawImage(i,-x,-y);let a=q.getImageData(0,0,w,h),b=a.data;
for(let j=0;j<b.length;j+=4){let f=b[j+1]-Math.max(b[j],b[j+2]);if(f>4){b[j+3]=255-4*f;b[j+1]-=f}}
q.putImageData(a,0,0);return z}
function init(){
for(let i=0;i<8;i++){let k=i%4;H.push(sprite(hero,[0,407,777,1152][k],i>3?512:0,[405,362,374,384][k],510))}
for(let i=0;i<4;i++){C.push(sprite(cart,i%2*836,Math.floor(i/2)*470,836,470));let a=[0,320,644,910,1254],x=[0,229,423,635,859,1057,1254];E.push(Array.from({length:6},(_,j)=>sprite(extras,x[j],a[i],x[j+1]-x[j],a[i+1]-a[i])))}
}
function dot(x,y,w,h,color){c.fillStyle=color;c.beginPath();c.ellipse(x,y,w,h,0,0,7);c.fill()}
function walk(j,x,y,h,dir,f){let a=E[j][f%6];dot(x,y,h*.29,h*.03,'#20102977');c.save();c.translate(x,y);c.scale(dir*h/a.height,h/a.height);c.drawImage(a,-a.width*.5,-a.height+[13,18,15,25][j]);c.restore()}
init()
let src={};for(let k of ['dodge','road','kneel','girl','turn','wipe','gift','edmund']) src[k]=await loadImage(k=='road'?'../../02_Lugares/Botas.png':'../../03_Gestos/'+k+'.png')
for(let k of ['portal','visor','cesto','dupla','lider','mineiro','lanterna'])src[k]=await loadImage('ep/arte/'+k+'.png')
src.cave=await loadImage('../../v3/arte/Entrada.png')
const A=Array.from({length:8},(_,k)=>sprite(src.portal,Math.round(k%4*443.5),Math.floor(k/4)*443,443,443))
const bits=['town','portal','visor','dodge','cesto','road','kneel','girl','wipe','gift','girl','turn','edmund','turn','dupla','lider','dupla','lider','lanterna','visor','mineiro','lanterna','mineiro','cave','end']
const start=[0,3,6.5,8.5,10.5,11.5,13.5,15,16.25,18,20.5,21.75,22.75,24,25,27.5,30,32.5,35,37,39,41,43.5,46.5,50,53].map(x=>x*24)
const seq=[null,null,[0,1,2,3,4,5,6,7],[0,1,2,3,4,5,6,7],[0,1,2,3,4,5,6,7],null,[0,1,2,3,4,5,6,7],[0,1,2,3,4,5,6],[0,1,2,3,4,5,4,3,4,5,6,7],[0,1,2,3,4,5,6,7],[5,6,7],[0,1,2,3],[0,1,2,3,4,5],[3,4,5,6,7],[0,1,2,3,3,4],[0,1,2,1,2,3,2,1,3,4],[4,5,6,7],[4,3,4,5,4,5,6,7],[0,1,2,3,4,5,6,7,6,5,4,3,2,1],[7,6,5,4,5,6,7],[0,1,2,3,4,3,4,5],[2,3,4,5,6,7,6,5,4,3,2,1,0],[5,6,5,6,7,6,5,6,7],null,null]
const dur=[null,null,[8,5,4,6,4,4,6,11],[8,6,5,4,4,5,6,10],[5,3,3,3,3,2,2,3],null,[6,5,4,4,3,3,4,7],[4,3,3,4,4,5,7],null,[8,6,6,5,5,7,9,14],[5,8,17],null,null,[4,4,3,4,9],[6,6,6,9,11,22],null,[12,8,15,25],null,null,[8,6,7,11,6,5,5],[10,5,4,6,4,4,6,9],null,[7,6,6,6,7,6,7,8,19]]
function drawcel(i,k,n,total){
 let a=src[k],list=seq[i],f=list[Math.floor(n/total*list.length)]
 if(dur[i]){let left=n;for(let j=0;j<list.length;j++){f=list[j];left-=dur[i][j];if(left<0)break}}
 let cut=k=='turn'?550:591,x=f%2?cut:0,y=Math.floor(f/2)*332.5,w=f%2?1182-cut:cut,h=332.5
 let ww=Math.min(w-16,(h-16)*16/9),hh=ww*9/16
 c.save()
 if(k=='girl'){c.translate(1280,0);c.scale(-1,1)}
 c.drawImage(a,x+(w-ww)/2,y+(h-hh)/2,ww,hh,0,0,1280,720)
 c.restore()
 if(k=='lanterna'){let X=[296,303,337,375,508,585,646,675][f];glow(X,505,173,'rgba(255,137,33,'+(.19+.08*sin(n*1.7))+')')}
}
function txt(str,x,y,sz,face,col,align='center',space=0){
 c.save();c.textAlign=align;c.font='bold '+sz+'px "'+face+'"';c.letterSpacing=space+'px';c.fillStyle=col;c.shadowColor='#100822';c.shadowBlur=7;c.fillText(str,x,y);c.restore()
}
function rect(col,x=0,y=0,w=1280,h=720){c.fillStyle=col;c.fillRect(x,y,w,h)}
function glow(x,y,w,col){let g=c.createRadialGradient(x,y,0,x,y,w);g.addColorStop(0,col);g.addColorStop(1,'#ff801000');rect(g,x-w,y-w,w*2,w*2)}
let clip=x=>Math.max(0,Math.min(x,1)),smooth=x=>clip(x)**2*(3-2*clip(x))
function birds(t,scale){
 for(let j=0;j<11;j++){
 let x=1490-440*t-j*42,y=112+sin(j*16)*44+25*cos(t+j)+22*sin(t*1.5)
 c.save();c.translate(x,y);let b=(.41+.15*(j%4))*scale;c.scale(b,b);c.rotate(.11*sin(t*7+j))
 let z=sin(t*15+j*3.4)*16
 c.beginPath();c.moveTo(-20,z);c.quadraticCurveTo(-13,z*.4-7,0,0);c.quadraticCurveTo(9,z*.32-5,20,z);c.quadraticCurveTo(6,z*.15,0,5);c.quadraticCurveTo(-4,z*.2,-20,z);c.fillStyle='#1a1320';c.fill();c.restore()
 }}
function dust(t,m){c.save();c.globalCompositeOperation='screen'
for(let j=0;j<73;j++){
 let x=(j*421.41+14*t+31*t*sin(j)+2000)%1460-80,y=(j*181.477+3300-(7+j%14)*t+9*sin(j+3*t))%768
 dot(x,y,1+.37*(j%4),1+.33*(j%4),'rgba(255,191,95,'+(m*(.22+.2*sin(t*2+j)))+')')
}c.restore()}
let test=process.argv[2]
for(let num=0;num<1272;num++){
 let i=start.findLastIndex(s=>num>=s),n=num-start[i],total=start[i+1]-start[i],u=n/total,t=num/24,k=bits[i]
 if(test&&n!=Math.floor(total*.48)&&!(i==1&&n==3))continue
 c.save();rect('#10091b')
 if(i==0){
 c.drawImage(town,0,0,1280,720);birds(t,1.12)
 let x=1390-166*t;dot(x,607,123,11,'#2b112968');c.drawImage(C[Math.floor(num/3)%4],x-125,490,250,141)
 glow(166,102,321,'#ffba7645')
 }else if(i==1){
 let w=808-60*u
 c.drawImage(market,1048-w*.5,3,w,w*9/16,0,0,1280,720)
 let f=Math.floor(n/3),sz=620-140*u,ax=568+55*u+6*sin(t*6.28),ay=724-43*u
 walk(3,939-105*u,642+28*u,151,-1,f);walk(0,190+315*u,666+31*u,209,1,f+2);walk(1,1170-299*u,661+28*u,223,-1,f+5)
 dot(ax+10,ay-26,sz*.18,sz*.036,'#1b0b2299')
 let id=[0,1,2,3,4,5,6,7][f%8],a=A[id]
 c.drawImage(a,ax-.636*sz,ay-sz+4*cos(4*Math.PI*t),sz,sz)
 if(n>58){c.save();c.filter='brightness(65%) blur(3px)';walk(0,1650-73*(n-58),1050,907,-1,f);c.restore()}
 }else if(k=='road'){
 c.drawImage(src.road,0,0,1280,720);let q=n/24,r=Math.max(0,1-q/1.78),x=548+608*r**1.67,z=q<.445?656*(1-(q/.445)**2):q<.825?88*sin((q-.445)*Math.PI/.38):q<1.04?24*sin((q-.825)*Math.PI/.215):q<1.25?6*Math.abs(sin((q-1.04)*15)):0
 let h=557-43*r+2*sin(41*q)*r
 dot(x+25,h,103+z*.13,14,'rgba(25,5,21,'+(.57/(1+.02*z))+')');dot(x,h,49,8,'rgba(15,6,22,'+(.83/(1+.08*z))+')')
 let im=await loadImage('fruit/'+String(n).padStart(3,'0')+'.png');c.drawImage(im,x-101,h-165-z,202,202)
 for(let j=0;j<24;j++){let p=(q-.445)*2;if(p>0&&p<1)dot(925+sin(j*31)*p*159,516-88*p*(1-p)*(2+sin(j)),1+j%3,1.4,'rgba(255,187,94,'+(1-p)*.68+')')}
 }else if(i==23){
 c.drawImage(src.cave,0,0,1280,720)
 rect('#06051637');glow(659,225,123,'rgba(255,130,35,'+(.32+.09*cos(n*1.4))+')')
 for(let j of [17,39,64])if(n>=j){let v=(n-j)/24;rect('rgba(0,1,15,'+(.41*Math.exp(-9*v))+')');for(let a=0;a<12;a++){let s=v-.016*a;if(s>0&&s<.65)dot(521+a*19+sin(a*78)*29,213+380*s*s,1+a%3,3,'rgba(232,143,79,'+(.7-s)+')')}}
 rect('rgba(2,1,8,'+smooth((n-65)/15)+')')
 }else if(i==24){
 rect('#0b080e');glow(640,372,468,'#64131852')
 }else{
 drawcel(i,k,n,total)
 if(i==3&&n<16){c.save();c.filter='brightness(54%) blur(4px)';walk(1,146-46*n,890,850,-1,Math.floor(n/3));c.restore()}
 if(i==6)walk(1,1240-230*u,453,105,-1,Math.floor(n/4))
 if(i==11)walk(0,947+146*u,431,95,1,Math.floor(n/4))
 if(i==8)glow(459,354,75,'rgba(255,189,88,'+.45*Math.max(0,sin(u*10))+')')
 if(i==22)rect('rgba(11,9,35,'+(.15*u)+')')
 }
 if(i<23)glow(k=='girl'?1100:178,75,372,'rgba(255,148,56,'+(.128+.028*sin(t*4))+')')
 dust(t,i>=23?.38:.84)
 let g=c.createRadialGradient(640,350,238,640,350,764);g.addColorStop(0,'#13082900');g.addColorStop(1,'#0f031864');rect(g)
 if(i==0){
 c.save();c.globalAlpha=smooth((n-3)/13)*smooth((72-n)/11)
 let d=c.createLinearGradient(0,0,664,0);d.addColorStop(0,'#130b19f8');d.addColorStop(1,'#13071900');rect(d,0,458,664,168);rect('#e34527',59,484,6,109)
 txt('PEDRA ALTA',88,554,71,'Cormorant Garamond','#ffefcb','left',2);txt('ALDEIA DOS MERCADORES',91,587,19,'Lato','#ffd48e','left',3);c.restore()
 if(n<9)rect('rgba(11,3,11,'+(1-n/9)+')')
 }
 if(i==24){
 c.save();c.globalAlpha=smooth((n+1)/7)*smooth((72-n)/11)
 txt('LvR    S T U D I O S',640,187,20,'Lato','#f87e53','center',3);txt('ELIZEU',640,362,148,'Cormorant Garamond','#fff3db','center',12)
 txt('O GUERREIRO SANTIFICADO',640,422,25,'Lato','#fddcb5','center',6);rect('#e03f2a',540,468,200,3);txt('O DEMÔNIO DO MEDO',640,533,25,'Lato','#fff0d7','center',5);c.restore()
 }
 c.restore()
 if(test)fs.writeFileSync('ep/test/'+String(num).padStart(4,'0')+'.jpg',cv.toBuffer('image/jpeg',92))
 else if(!process.stdout.write(cv.data()))await new Promise(r=>process.stdout.once('drain',r))
}
})().catch(e=>{console.error(e);process.exit(1)})
