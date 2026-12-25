// Muestra: teatro de papel con grabados. Todo depende de t, para poder exportar cuadro por cuadro.
const DUR=18.4,V0=1.3,W=1920,H=1080,cv=document.getElementById('c');let g=cv.getContext('2d');
const INK='#2b2118',PAP='#ece2cc',ROJO='#a63a26',AZUL='#2c3f5c';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const out=(a,b,x)=>1-Math.pow(1-cl((x-a)/(b-a)),3);
const rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
let I={},PF,PAL,SUB=[],GR;
// cámara: escala z y centro (x,y) con profundidad p (1 = plano principal)
function capa(im,cx,cy,z,p,{x=0,y=0,w=W,al=1,rot=0,px=0,py=0}={}){const s=1+(z-1)*p,h=w*im.height/im.width;g.save();g.globalAlpha=al;g.translate(W/2,H/2);g.scale(s,s);g.translate(-W/2-(cx-W/2)*p,-H/2-(cy-H/2)*p);g.translate(x+px,y+py);g.rotate(rot);g.drawImage(im,-px,-py,w,h);g.restore()}
// humo dibujado a tinta: lóbulos con contorno y rayado curvo
const HC=document.createElement('canvas'),HG=HC.getContext('2d');
function humo(x,y,r,sd,al=1,e=0){if(al<=0||r<2)return;const S=Math.ceil(r*3.6);HC.width=HC.height=S;const G=g;g=HG;humo0(S/2,S/2,r,sd,1,e);g=G;g.save();g.globalAlpha*=al;g.drawImage(HC,x-S/2,y-S/2);g.restore()}
function humo0(x,y,r,sd,al=1,e=0){g.save();g.globalAlpha=al;g.lineCap='round';const n=9,L=[];for(let i=0;i<n;i++){const a=i/n*6.283+rnd(sd+i)*.8+e*.12,d=r*(.42+.34*rnd(sd+i*3.1));L.push([x+Math.cos(a)*d*1.25,y+Math.sin(a)*d*.8,r*(.36+.26*rnd(sd+i*7.7))])}L.push([x,y,r*.62]);
 g.strokeStyle=INK;g.lineWidth=cl(r*.02,1.6,3.4);for(const[a,b,c]of L){g.beginPath();g.arc(a,b,c,0,7);g.stroke()}g.fillStyle='#f3ecd9';for(const[a,b,c]of L){g.beginPath();g.arc(a,b,c,0,7);g.fill()}
 g.lineWidth=cl(r*.011,1,2.2);for(let i=0;i<L.length;i++){const[a,b,c]=L[i],o=.5+rnd(sd+i*5)*.9;for(let k=0;k<6;k++){g.globalAlpha=al*(.62-.08*k);g.beginPath();g.arc(a,b,c*(.93-.1*k),o+.1*k,o+1.75-.17*k);g.stroke()}
  if(i%2){g.globalAlpha=al*.55;g.beginPath();for(let q=0;q<26;q++){const u=q/25*5.5,rr=c*.42*(1-u/6.6);g.lineTo(a-c*.2+Math.cos(u+rnd(sd+i))*rr,b-c*.2+Math.sin(u+rnd(sd+i))*rr)}g.stroke()}}g.restore()}
function fogonazo(x,y,r,k,ang=0){if(k<=0)return;g.save();g.translate(x,y);g.rotate(ang);g.globalAlpha=k;g.fillStyle='#fff3c4';g.strokeStyle=INK;g.lineWidth=3;for(const[f,c]of[[1,'#d9822b'],[.68,'#f6c65a'],[.4,'#fff6d6']]){g.fillStyle=c;g.beginPath();for(let i=0;i<18;i++){const a=i/18*6.283,q=(i%2?.36:.7+.5*rnd(i+3))*r*f*(1+.9*Math.max(0,Math.cos(a)));g.lineTo(Math.cos(a)*q,Math.sin(a)*q*.8)}g.closePath();g.fill();if(f==1)g.stroke()}
 g.strokeStyle='#6b3a17';g.lineWidth=2.5;for(let i=0;i<22;i++){const a=(rnd(i+9)-.5)*2.4;g.beginPath();g.moveTo(Math.cos(a)*r*1.1,Math.sin(a)*r*1.1);g.lineTo(Math.cos(a)*r*(1.5+rnd(i)),Math.sin(a)*r*(1.5+rnd(i)));g.stroke()}g.restore()}
const F=(z,b=400,i='')=>`${i} ${b} ${z}px OS`;
function letra(t,x,y,z,{b=400,i='',c=INK,al=1,a='left',sep=0}={}){g.save();g.globalAlpha=al;g.font=F(z,b,i);g.letterSpacing=sep+'px';g.textAlign=a;g.fillStyle=c;g.fillText(t,x,y);g.restore()}
// tarjeta de papel con doble filete
function cartela(x,y,w,h,k,rot=0){if(k<=0)return 0;g.save();g.globalAlpha=cl(k*1.5);g.translate(x+w/2,y+h/2+(1-k)*26);g.rotate(rot);g.shadowColor='rgba(30,18,8,.42)';g.shadowBlur=22;g.shadowOffsetY=9;g.fillStyle='#f1e8d3';g.fillRect(-w/2,-h/2,w,h);g.shadowColor='transparent';g.strokeStyle=INK;g.lineWidth=3;g.strokeRect(-w/2+9,-h/2+9,w-18,h-18);g.lineWidth=1.2;g.strokeRect(-w/2+15,-h/2+15,w-30,h-30);g.restore();return k}
const paso=t=>Math.floor(t*12)/12; // figuras a 12 poses por segundo

function e1(t){const k=t/4,z=mix(1.03,1.2,ss(0,4.2,t)),cx=mix(960,930,k),cy=mix(560,520,k),q=paso(t);
 capa(I.p_fondo,cx,cy,z,.9);
 // tiradores: capa y disparos
 const s=W/2048;capa(I.p_cresta,cx,cy,z,.9,{x:1480*s,y:0,w:I.p_cresta.width*s});
 const M=[[1587,206],[1640,198],[1700,190],[1762,160],[1820,160],[1884,126],[1960,96]];g.save();const zz=1+(z-1)*.9;g.translate(W/2,H/2);g.scale(zz,zz);g.translate(-W/2-(cx-W/2)*.9,-H/2-(cy-H/2)*.9);
 for(let i=0;i<9;i++){const m=M[(i*3)%7],t0=.7+i*.36,e=t-t0;if(e<0||e>2.6)continue;const x=m[0]*s-8,y=m[1]*s;if(e<.1)fogonazo(x-6,y,15,1,Math.PI+.1);humo(x-16-e*16,y-e*11,8+15*Math.sqrt(e),i*13,(1-ss(1,2.6,e))*.95,e)}g.restore();
 // columna en marcha
 for(const[n,p,f,A]of[[3,1.02,0,2],[2,1.1,.5,4],[1,1.16,0,7]]){const im=I['p_col'+n],u=(q*1.75+f)%1,b=Math.abs(Math.sin(u*Math.PI*2)),px=[0,190,380,560][n]*s;capa(im,cx,cy,z,p,{x:[0,78,30,6][n],y:260*s+(n==1?10:n==2?5:0)-b*A,w:im.width*s,rot:Math.sin(u*6.283)*.008*(n==1?1:.7),px,py:760*s})}
 const a=out(.55,1.2,t)*(1-ss(3.55,3.9,t));if(a>0){cartela(1150,640,650,206,a,-.012);g.save();g.translate(0,(1-a)*26);letra('28 de abril de 1862',1475,730,66,{b:700,a:'center',al:a});g.globalAlpha=a;g.fillStyle=ROJO;g.fillRect(1395,754,160,3);letra('Cumbres de Acultzingo',1475,806,42,{i:'italic',a:'center',al:a});g.restore()}}

let MONT;function monte(){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),Z=PF.z,X=i=>150+i/239*1480,Y=z=>800-(z-Z[0])*.86;MONT={c,X,Y};
 // sierra lejana
 x.strokeStyle=INK;x.globalAlpha=.3;x.lineWidth=1.6;for(let l=0;l<2;l++){const f=u=>560-l*70-90*Math.sin(u*.0021+l*2)-40*Math.sin(u*.0071+l)-14*Math.sin(u*.031+l*4);x.beginPath();for(let u=0;u<=W;u+=6)x.lineTo(u,f(u));x.stroke();for(let u=0;u<W;u+=9){const h=26+60*rnd(u+l);x.beginPath();x.moveTo(u,f(u)+3);x.lineTo(u-h*.35,f(u)+h);x.stroke()}}
 x.globalAlpha=1;const pts=[[-10,Y(Z[0])+10],...Z.map((z,i)=>[X(i),Y(z)]),[X(239)+90,Y(Z[239])-14],[W+10,Y(Z[239])+16]];const tierra=()=>{x.beginPath();x.moveTo(-10,H);pts.forEach(p=>x.lineTo(...p));x.lineTo(W+10,H);x.closePath()};
 tierra();x.fillStyle='#e2d5b8';x.fill();x.save();tierra();x.clip();
 const top=u=>{let i=0;while(i<pts.length-2&&pts[i+1][0]<u)i++;const[a,b]=[pts[i],pts[i+1]];return mix(a[1],b[1],cl((u-a[0])/(b[0]-a[0])))};
 for(let u=-300;u<W+60;u+=6.5){const y=top(Math.max(u,-9));let v=y+2,xx=u;x.lineWidth=1+1.1*rnd(u);x.globalAlpha=.85;x.beginPath();x.moveTo(xx,v);const h=70+150*rnd(u*1.7);x.quadraticCurveTo(xx+h*.10,v+h*.5,xx+h*.34,v+h);x.stroke()}
 // estratos
 for(let l=0;l<11;l++){x.globalAlpha=.5;x.lineWidth=1.3;x.beginPath();for(let u=0;u<=W;u+=10){const y=top(u)+95+l*46+13*Math.sin(u*.006+l*1.3)+4*Math.sin(u*.05+l);(rnd(Math.floor(u/70)+l*31)>.16)?x.lineTo(u,y):x.moveTo(u,y)}x.stroke()}
 x.globalAlpha=.32;x.lineWidth=1;for(let u=-900;u<W;u+=15){x.beginPath();x.moveTo(u,H);x.lineTo(u+900,H-900);x.stroke()}x.restore();
 x.lineWidth=5;x.strokeStyle=INK;x.beginPath();pts.forEach(p=>x.lineTo(...p));x.stroke();
 // vegetación
 x.lineWidth=1.8;for(let i=0;i<64;i++){const u=20+i*30+rnd(i)*18,y=top(u),h=14+16*rnd(i*3);if(u>1640||i%5==0)for(let k=0;k<7;k++){x.beginPath();x.moveTo(u,y);x.lineTo(u+(k-3)*h*.24,y-h*(1-.07*Math.abs(k-3)));x.strokeStyle=k%2?'#5c6236':INK;x.stroke()}}}
function e2(t){const a=t-3.9,Z=PF.z,k=ss(.35,2.75,a),z=mix(1.0,1.07,a/3.3);g.fillStyle=PAP;g.fillRect(0,0,W,H);g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-W/2-6*a,-H/2-8*a);g.drawImage(MONT.c,0,0);
 const n=k*239,iy=i=>{const f=Math.floor(i),b=Math.min(239,f+1);return mix(MONT.Y(Z[f]),MONT.Y(Z[b]),i-f)};
 g.strokeStyle=ROJO;g.lineWidth=11;g.lineJoin=g.lineCap='round';g.beginPath();for(let i=0;i<=n;i++)g.lineTo(MONT.X(i),iy(i)-3);g.lineTo(MONT.X(n),iy(n)-3);g.stroke();
 // columna sobre el perfil (recortes de los propios zuavos)
 const im=I.zu,c=[[60,480,430,560],[585,235,545,640],[1185,60,450,690]],q=paso(t);
 for(let j=4;j>=0;j--){const i=n-j*13;if(i<0)continue;const b=c[1],y=iy(i),x=MONT.X(i),f=Math.abs(Math.sin(q*9+j)),an=Math.atan2(iy(Math.min(239,i+8))-iy(Math.max(0,i-8)),MONT.X(i+8)-MONT.X(i-8));g.save();g.translate(x,y-f*5);g.rotate(an*.35);g.drawImage(I.zmini,-62,-141,124,146);g.restore()}
 // cota
 const yA=MONT.Y(Z[0]),yB=iy(n),xc=1765;g.strokeStyle=INK;g.lineWidth=3;g.setLineDash([10,8]);g.beginPath();g.moveTo(MONT.X(0),yA);g.lineTo(xc+20,yA);g.stroke();g.setLineDash([]);
 g.restore();
 const m=Math.round((mix(Z[Math.floor(n)],Z[Math.min(239,Math.floor(n)+1)],n%1)-Z[0])/10)*10;
 const kk=out(.1,.5,a);cartela(110,96,690,250,kk,-.008);letra('Subida aproximada',455,170,40,{i:'italic',a:'center',al:kk});letra(`${m} m`,455,278,108,{b:700,a:'center',al:kk,c:ROJO});letra('en unos 8 km de camino',455,320,31,{a:'center',al:kk});
 cartela(96,846,250,74,kk);letra('Acultzingo',221,896,38,{b:700,al:kk,a:'center'});cartela(1500,846,330,74,kk);letra('Las Cumbres',1665,896,38,{b:700,al:kk,a:'center'});
 letra('Perfil del camino y relieve actuales · escala vertical ampliada',W-60,1052-94,26,{i:'italic',a:'right',al:.0*kk})}

function fondo(z,x,y,al=.55){g.fillStyle=PAP;g.fillRect(0,0,W,H);g.save();g.globalAlpha=al;g.filter='blur(3px)';g.translate(W/2,H/2);g.scale(z,z);g.drawImage(I.p_fondo,-x,-y,W,H);g.restore()}
function e3(t){const a=t-7.15,z=mix(1.06,1.17,a/2.4),q=paso(t),b=Math.sin(q*7);fondo(1.75,1150-14*a,380-10*a,.6);
 for(let i=0;i<4;i++)humo(mix(1300,1220,a/2.4)+i*170-a*30,120+60*rnd(i)-a*6,95+20*a+24*rnd(i+2),40+i*9,.72,a);
 capa(I.zu,mix(900,1010,a/2.4),mix(590,520,a/2.4),z,1.05,{x:-10+b*1.5,y:mix(26,-6,out(0,2.4,a))+Math.abs(b)*4,rot:b*.0022,px:960,py:1080});
 // tiros que pasan y piedra que salta
 for(let i=0;i<5;i++){const e=(a-.25-i*.42)/.16;if(e>0&&e<1){const x=mix(1900,200,e),y=60+i*70+mix(0,260,e);g.save();g.strokeStyle=INK;g.globalAlpha=.7;g.lineWidth=3;g.beginPath();g.moveTo(x,y);g.lineTo(x+240,y-37);g.stroke();g.restore()}
  const r=a-.4-i*.42;if(r>0&&r<.6)for(let k=0;k<9;k++){const v=rnd(i*9+k)-.5,X=[500,1080,760,1420,300][i]+v*300*r*2,Y=[930,800,880,640,960][i]-(260*rnd(k+i)+80)*r+620*r*r;g.fillStyle=k%2?INK:'#cbb892';g.globalAlpha=1-r/.6;g.fillRect(X,Y,6+5*rnd(k),5+4*rnd(k+4));g.globalAlpha=1}}
}
const T1=9.98,T2=11.05;
function reloj(x,y,r,k,h){if(k<=0)return;g.save();g.translate(x,y+(1-k)*-30);g.globalAlpha=k;g.shadowColor='rgba(30,18,8,.45)';g.shadowBlur=22;g.shadowOffsetY=8;g.fillStyle='#b98d3e';g.beginPath();g.arc(0,0,r*1.13,0,7);g.fill();g.fillRect(-r*.1,-r*1.3,r*.2,r*.25);g.shadowColor='transparent';g.strokeStyle=INK;g.lineWidth=4;g.stroke();g.beginPath();g.arc(0,-r*1.42,r*.17,0,7);g.lineWidth=9;g.strokeStyle='#b98d3e';g.stroke();g.strokeStyle=INK;g.lineWidth=3;g.beginPath();g.arc(0,0,r*1.13,0,7);g.stroke();g.fillStyle='#f7f0de';g.beginPath();g.arc(0,0,r,0,7);g.fill();g.stroke();
 g.fillStyle='rgba(166,58,38,.32)';g.beginPath();g.moveTo(0,0);g.arc(0,0,r*.94,-Math.PI/2,-Math.PI/2+h/12*6.283);g.fill();
 for(let i=0;i<60;i++){const a=i/60*6.283,l=i%5?.93:.84;g.lineWidth=i%5?1.4:4;g.beginPath();g.moveTo(Math.cos(a)*r*.98,Math.sin(a)*r*.98);g.lineTo(Math.cos(a)*r*l,Math.sin(a)*r*l);g.stroke()}
 const m=(a,l,w)=>{g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(-Math.sin(a)*r*.12,Math.cos(a)*r*.12);g.lineTo(Math.sin(a)*r*l,-Math.cos(a)*r*l);g.stroke()};m(h/12*6.283,.5,8);m(h*6.283,.8,4);g.fillStyle=INK;g.beginPath();g.arc(0,0,7,0,7);g.fill();g.restore()}
function e4(t){const a=t-9.45,d=Math.max(0,1-(t-T1)/.4)*(t>T1),d2=Math.max(0,1-(t-T2)/.4)*(t>T2),r=d+d2,sx=(rnd(Math.floor(t*25))-.5)*22*r,sy=(rnd(Math.floor(t*25)+7)-.5)*16*r,z=mix(1.02,1.09,a/2.5);
 g.save();g.translate(sx,sy);fondo(1.5,mix(1080,1050,a/2.5),300,.5);
 const back=t>T1?-34*Math.exp(-(t-T1)*3)*ss(T1,T1+.05,t):0,back2=t>T2?-34*Math.exp(-(t-T2)*3)*ss(T2,T2+.05,t):0;
 capa(I.p_canon,970,560,z,1,{x:back+back2-10,y:-4});
 const bx=930+30,by=512;for(const[T,sd]of[[T1,5],[T2,71]]){const e=t-T;if(e<0)continue;fogonazo(bx+70,by-8,150,1-ss(.06,.2,e),-.12);if(e>.07)for(let i=0;i<8;i++){const v=out(0,1.8,e);humo(bx+70+(20+i*112)*v,by-20-(i%3)*46*v-e*24,(34+66*rnd(i+sd))*Math.sqrt(cl(e*2.4,0,3.2)),sd+i*11,.97-ss(1.1,2.8,e)*.6,e)}}
 g.restore();
 reloj(1650,250,122,out(.05,.5,a),3*ss(.25,2.0,a));const k=out(1.0,1.4,a);if(k>0){cartela(1490,432,320,92,k,.01);letra('Cerca de 3 horas',1650,490,36,{b:700,a:'center',al:k})}
 const w=Math.max(1-ss(0,.1,t-T1)*1,0)*(t>=T1)+Math.max(1-ss(0,.1,t-T2),0)*(t>=T2);if(w>0){g.fillStyle=`rgba(255,246,214,${.75*w})`;g.fillRect(0,0,W,H)}}
function e5(t){const a=t-11.95,z=mix(1.0,1.13,ss(0,6.4,a)),q=paso(t),b=Math.sin(q*2.2);fondo(1.55,mix(900,880,a/6),330,.5);
 let G=g.createLinearGradient(0,0,0,H);G.addColorStop(0,`rgba(196,110,58,${.34*ss(0,3,a)})`);G.addColorStop(1,'rgba(196,110,58,0)');g.fillStyle=G;g.fillRect(0,0,W,H);
 for(let i=0;i<6;i++)humo(100+i*380+a*(14+6*i%9),200+110*rnd(i+4),(120+60*rnd(i))*(1+.05*a),200+i*17,.5*(1-ss(2,6,a)*.6),a*.6);
 capa(I.ar,960,600,1.055+(z-1)*.28,1,{x:46,y:96+b*1.6,rot:b*.0012,px:960,py:1080});
 const k=out(.35,.95,a);cartela(52,84,424,330,k,-.012);letra('José María',264,176,60,{b:700,a:'center',al:k});letra('Arteaga',264,242,60,{b:700,a:'center',al:k});g.globalAlpha=k;g.fillStyle=ROJO;g.fillRect(194,266,140,3);g.globalAlpha=1;letra('Herido al defender',264,322,33,{i:'italic',a:'center',al:k});letra('las Cumbres',264,364,33,{i:'italic',a:'center',al:k})}

// oficial: plano corto antes del cañón
function e35(t){const a=t-9.45;fondo(2.1,1250,300,.55);capa(I.p_oficial,960,540,1,1,{x:-1330-a*16,y:-330+a*4,w:W*1.72})}

const CO=[0,3.9,7.15,9.45,11.95,99],ES=[e1,e2,e3,e4,e5];
function pie(){return 0}
function sub(t){for(const s of SUB)if(t>=s.a&&t<s.b){const k=Math.min(ss(s.a,s.a+.1,t),1);g.save();g.font=F(46,400);const w=g.measureText(s.t).width+86;g.globalAlpha=.95*k;g.shadowColor='rgba(30,18,8,.4)';g.shadowBlur=14;g.shadowOffsetY=4;g.fillStyle='#f1e8d3';g.fillRect(W/2-w/2,H-138,w,78);g.shadowColor='transparent';g.fillStyle=INK;g.globalAlpha=k;g.fillRect(W/2-w/2+10,H-128,w-20,1.5);g.fillRect(W/2-w/2+10,H-70,w-20,1.5);g.textAlign='center';g.fillText(s.t,W/2,H-84);g.restore()}}
function papel(t){g.save();g.globalCompositeOperation='multiply';g.globalAlpha=.5;const o=Math.floor(t*8);g.drawImage(GR,-(rnd(o)*200),-(rnd(o+5)*200));g.restore();const G=g.createRadialGradient(W/2,H/2,H*.55,W/2,H/2,W*.62);G.addColorStop(0,'rgba(70,40,14,0)');G.addColorStop(1,'rgba(70,40,14,.38)');g.fillStyle=G;g.fillRect(0,0,W,H)}
function dib(t){let i=0;while(t>=CO[i+1])i++;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle=PAP;g.fillRect(0,0,W,H);g.save();ES[i](t);g.restore();
 // cambio de escena: la hoja nueva entra deslizándose sobre la anterior (salvo el corte al cañón)
 const e=t-CO[i];if(i&&i!=3&&e<.32){const T=document.createElement('canvas');T.width=W;T.height=H;T.getContext('2d').drawImage(cv,0,0);g.save();ES[i-1](t);g.restore();const x=W*(1-out(0,.32,e));g.save();g.shadowColor='rgba(20,10,4,.6)';g.shadowBlur=50;g.drawImage(T,x,0);g.restore()}
 papel(t);if(i!=1){g.globalAlpha=.88;g.fillStyle='#f1e8d3';g.fillRect(W-226,H-58,196,40);g.globalAlpha=1;letra('Escena ilustrada',W-128,H-30,25,{i:'italic',a:'center'})}if(i==1)letra('Relieve y camino actuales. Escala vertical ampliada',W-44,H-30,25,{i:'italic',a:'right',c:'#2b2118',al:1});sub(t);
 const n=Math.max(1-ss(0,.7,t),ss(DUR-.9,DUR-.06,t));if(n>0){g.globalAlpha=n;g.fillStyle=PAP;g.fillRect(0,0,W,H);g.globalAlpha=1}}
window.foto=(t,q=.95)=>{dib(t);return cv.toDataURL('image/jpeg',q)};
window.listo=(async()=>{const im=n=>new Promise((r,x)=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>x(n);i.src=n});for(const n of['p_cresta','p_col1','p_col2','p_col3','p_canon','p_oficial','zu','ar'])I[n]=await im(n+'.png');I.p_fondo=await im('p_fondo.jpg');I.zmini=await im('zmini.png');PF=await(await fetch('perfil.json')).json();PAL=(await(await fetch('palabras.json')).json()).e5;
 await Promise.all([document.fonts.load('400 40px OS'),document.fonts.load('700 40px OS'),document.fonts.load('italic 400 40px OS')]);
 const w=PAL.map(p=>({t:p.text||p.word||p.w,a:p.start+V0,b:p.end+V0})).filter(p=>p.a<13.2+V0-.05);const L=[4,8,13,18,23,28];let c=[];
 w.forEach((p,i)=>{c.push(p);const s=c.map(x=>x.t).join(' ');if(/[.,;]$/.test(p.t)&&(s.length>12)||i==w.length-1){SUB.push({t:s,a:c[0].a-.05,b:0,f:p.b});c=[]}});SUB.forEach((s,i)=>s.b=Math.min(i<SUB.length-1?SUB[i+1].a:99,s.f+(i<SUB.length-1?.3:1.2)));
 GR=document.createElement('canvas');GR.width=W+220;GR.height=H+220;const x=GR.getContext('2d'),d=x.createImageData(GR.width,GR.height);for(let i=0;i<d.data.length;i+=4){const v=232+23*Math.random();d.data[i]=v;d.data[i+1]=v-2;d.data[i+2]=v-7;d.data[i+3]=255}x.putImageData(d,0,0);monte();return{DUR,SUB}})();
