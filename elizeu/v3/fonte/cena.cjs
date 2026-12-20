const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('fs')
let vert=process.argv[2]=='v',W=vert?720:1280,H=vert?1280:720,cv=createCanvas(W,H),c=cv.getContext('2d')
const sin=Math.sin,cos=Math.cos,r=(x)=>Math.min(1,Math.max(0,x)),sm=x=>r(x)**2*(3-2*r(x)),range=(x,a,b)=>sm((x-a)/(b-a)),pi=Math.PI
function rect(color,x=0,y=0,w=W,h=H){c.fillStyle=color;c.fillRect(x,y,w,h)}
function oval(x,y,w,h,col){c.fillStyle=col;c.beginPath();c.ellipse(x,y,w,h,0,0,2*pi);c.fill()}
function glow(x,y,w,col){let a=c.createRadialGradient(x,y,1,x,y,w);a.addColorStop(0,col);a.addColorStop(1,'rgba(255,116,34,0)');rect(a)}
function type(msg,x,y,size,face,col,space=0){c.fillStyle=col;c.font='bold '+size+'px "'+face+'"';c.textAlign='center';c.letterSpacing=space+'px';c.fillText(msg,x,y)}
function plate(im,z,x=.5,y=.5){
 let scale=Math.max(W/im.width,H/im.height)*z,w=im.width*scale,h=im.height*scale
 c.drawImage(im,(W-w)*x,(H-h)*y,w,h)
}
let seed=23,rand=()=>((seed=seed*16807%2147483647)/2147483647)
let parts=Array.from({length:165},()=>[rand(),rand(),rand(),rand()])
function dust(t,f){for(let [a,b,d,e] of parts){let x=((a+.038*t*(.16+d)+.017*sin(t+e*17))%1)*W,y=((b+10-.056*t*d)%1)*H;c.globalAlpha=(.33+.31*sin(t*2+e*27))*f;oval(x,y,.47+2*d**4,.63+2*d**4,'#ffcd86')}c.globalAlpha=1}
function darken(){let g=c.createRadialGradient(W*.49,H*.4,W*.155,W*.48,H*.45,Math.hypot(W,H)*.566);g.addColorStop(0,'#100d2300');g.addColorStop(1,'#04031bdb');rect(g)}
async function actor(id,x,y,h){
 let a=await loadImage('cache/'+String(id).padStart(4,'0')+'.png');c.drawImage(a,x-h*8/9,y-h/2,h*16/9,h)
}
;(async()=>{
let [A,B,D,POST]=await Promise.all(['Entrada','Galeria','Lampiao','Capa'].map(i=>loadImage('../arte/'+i+'.png')))
let test=process.argv[3]
for(let k=0;k<504;k++){
if(test&&![25,58,99,126,172,232,273,314,365,405,419,436,476].includes(k))continue
let t=k/24,x=W*.5,y=H*.5,pt=1
c.save();rect('#070410')
if(k<48){
 plate(A,1.03,.5,.51);glow(x,H*.31,110+9*sin(t*22),'#ff88297d');dust(t,.65);darken()
 type('PEDRA ALTA',x,H*.795,vert?35:29,'Lato','#ffebc4',6)
 rect('#fb4931',x-42,H*.82,84,3)
 type('A MINA',x,H*.86,16,'Lato','#fff5da',5)
 rect('rgba(4,3,11,'+(1-range(k,0,10))+')')
}else if(k<144){
 let u=(k-48)/96
 // A plataforma corre contra o passo de apoio.
 let h=H*(vert?.70:.84),speed=h*1.0667/2.24*.773,bw=Math.max(W+speed*4,H*1.777),bh=bw/1.777
 let dx=-4*speed*u,cy=H*(vert?.506:.489),floor=cy+.393*h,ax=x+(u-.5)*W*.125
 c.drawImage(B,dx,floor-.854*bh,bw,bh)
 rect('#060a253d')
 oval(ax,floor,h*.27,h*.029,'#10091fad')
 oval(ax,floor-3,h*.169,h*.016,'#0d06188d')
 await actor(1+k-48,ax,cy,h)
 c.globalCompositeOperation='screen';glow(120-120*u,120,H*.8,'#fd8c3955');c.globalCompositeOperation='source-over'
 dust(t,1);darken()
 let px=W*1.3-u*W*2.7
 c.save();c.translate(px,0);c.rotate(-.08);rect('#100e1c',0,-110,W*.113,H*1.3);rect('#4d2f2c',0,-110,6,H*1.3);rect('#211926',-7,H*.34,W*.12+11,60);c.restore()
}else if(k<204){
 let u=(k-144)/60,beat=[151,171,193].reduce((a,b)=>a+(k>=b?Math.exp(-(k-b)/4):0),0)
 c.translate(0,beat*5*sin(k));plate(D,1.026,vert?.915:.52,.56)
 let gx=vert?W*.585:W*.84,gy=H*.554,fl=(1-range(k,194,200))*(.72+.14*sin(k*.79)+.085*cos(k*.52))
 c.save();c.globalCompositeOperation='screen';c.globalAlpha=fl;glow(gx,gy,H*.46,'#ff7b18bc');glow(gx,gy,H*.161,'#ff9120e8')
 c.beginPath();c.moveTo(gx+H*.014,gy+.023*H);c.quadraticCurveTo(gx-H*.029,gy+H*.055,gx+.013*H*sin(k*.55),gy-.06*H*fl);c.quadraticCurveTo(gx+.025*H,gy,gx+.014*H,gy+.023*H);c.fillStyle='#fff7b7';c.fill();c.restore()
 dust(t,fl);darken();rect('rgba(4,6,22,'+(.22+.58*(1-fl))+')')
}else if(k<252){
 plate(B,1.53,.74,.15);rect('#0b102b91')
 await actor(97+Math.floor((k-204)*.40),W*.52,H*.87,H*1.84);darken();dust(t,.6)
}else if(k<288){
 plate(A,vert?1.35:2.3,.51,.55);rect('#07091acb')
 let a=range(k,255,266),b=range(k,274,286),l=H*(vert?.095:.155)
 for(let s of [-1,1]){
 c.save();c.translate(x+s*l*.55,y-12-22*a);c.scale(s,1);c.rotate(-.31);c.globalAlpha=a*(1-b)
 glow(0,0,l*.48,'#f9774288');c.fillStyle='#ffcb86';c.beginPath();c.moveTo(-l*.21,0);c.lineTo(l*.24,-l*.044);c.lineTo(-l*.059,l*.071);c.fill();c.restore()}
 dust(t,.52);darken();rect('rgba(2,2,9,'+b+')')
}else if(k<372){
 let u=(k-288)/84
 plate(B,1.44,.73,.38);rect('#06061799')
 await actor(265+k-288,W*(vert?.50:.647),H*(vert?.51:.57),H*(vert?.971:1.19))
 darken();dust(t,.57)
 let fade=range(k,288,302)*(1-range(k,362,372));c.save();c.globalAlpha=fade
 let tx=W*(vert?.50:.255),ty=H*(vert?.695:.424)
 if(vert)rect('#08091cbd',0,ty-57,W,180)
 c.shadowColor='#000';c.shadowBlur=9
 type('Mesmo com medo,',tx,ty,vert?43:41,'Playfair Display','#ffe8c3')
 type('confio em Ti.',tx,ty+55,vert?46:47,'Playfair Display','#ffe8c3')
 type('INSPIRADO NO SALMO 56,3',tx,ty+99,15,'Lato','#ffaf76',2);c.restore()
}else if(k<444){
 let j=k-372,a=Math.exp(-Math.abs(j-45)/3)
 plate(B,1.17,.45,.43);rect('#110a23aa')
 oval(x,H*(vert?.783:.88),W*.226,17,'#0d0b24aa')
 await actor(169+j,W*(vert?.466:.49),H*(vert?.457:.458),H*(vert?.79:1.02))
 let [p,q]=require('./cache/lamina.json')[j],h=H*(vert?.79:1.02),xx=W*(vert?.466:.49),yy=H*(vert?.457:.458)
 c.save();c.translate(xx+h*p[0],yy+h*p[1]);c.rotate(Math.atan2(q[1]-p[1],q[0]-p[0]))
 let len=h*Math.hypot(q[0]-p[0],q[1]-p[1])
 c.beginPath();c.moveTo(0,-h*.004);c.lineTo(len,0);c.lineTo(0,h*.003);c.closePath();c.fillStyle='#ebd4a4';c.fill()
 if(j>23&&j<43){let v=(j-23)/20;glow(v*len,0,20,'#ffeea9dd')}
 c.restore()
 if(a>.09){c.save();c.globalAlpha=a;c.strokeStyle='#fff4be';c.lineWidth=6;c.beginPath();c.arc(x,H*.51,H*.329,4.47,6.48);c.stroke();c.restore()}
 dust(t,1);darken();rect('rgba(255,216,155,'+(a*.39)+')')
}else{
 if(vert)plate(POST,1,.5,.53);else{plate(A,1,.5,.48);rect('#0b081ce0');let w=H*POST.width/POST.height;c.drawImage(POST,W*.098,0,w,H)}
 let tx=W*(vert?.5:.682),ty=H*(vert?.685:.455)
 if(vert){let grad=c.createLinearGradient(0,H*.41,0,H);grad.addColorStop(0,'#0e071100');grad.addColorStop(.47,'#0b0713dd');grad.addColorStop(1,'#04030eff');rect(grad)}
 dust(t,.85);darken();c.shadowColor='#16071b';c.shadowBlur=10
 type('LvR    S T U D I O S',tx,ty-110,18,'Lato','#fea372',2)
 type('ELIZEU',tx,ty,vert?104:113,'Cormorant Garamond','#fff2d6',4)
 type('O GUERREIRO SANTIFICADO',tx,ty+44,18,'Lato','#ffe6b6',4)
 rect('#e13c33',tx-66,ty+71,132,3);type('TRÊS BATIDAS',tx,ty+115,23,'Lato','#fff1dc',6)
 c.shadowBlur=0;c.shadowColor='transparent';if(k>495)rect('rgba(6,3,14,'+range(k,495,504)+')')
}
c.restore()
if(test)fs.writeFileSync('/tmp/tev/'+process.argv[2]+k+'.jpg',cv.toBuffer('image/jpeg',87))
else if(!process.stdout.write(cv.data()))await new Promise(resolve=>process.stdout.once('drain',resolve))
}
})().catch(e=>{console.error(e);process.exit(1)})
