import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js';
const INK=['#211a29','#00a0dc','#e2127f','#ffd800'];
function art(x,k,ink,w,h){x.fillStyle=INK[ink];const C=(a,b,r)=>{x.beginPath();x.arc(a*w,b*h,r*w,0,7);x.fill()};
 if(k==0){if(ink==1)C(.38,.36,.27);if(ink==2)C(.62,.36,.27);if(ink==3)C(.5,.54,.27);if(!ink){x.fillRect(.1*w,.82*h,.8*w,.025*h);x.fillRect(.1*w,.88*h,.5*w,.025*h)}}
 if(k==1){if(ink==3)x.fillRect(.08*w,.06*h,.84*w,.56*h);if(ink==2){x.beginPath();x.moveTo(.08*w,.62*h);x.lineTo(.5*w,.16*h);x.lineTo(.92*w,.62*h);x.fill()}if(ink==1)x.fillRect(.08*w,.42*h,.84*w,.2*h);if(!ink)for(let i=0;i<5;i++)x.fillRect(.08*w,(.7+i*.05)*h,(i%3==2?.5:.84)*w,.018*h)}
 if(k==2){if(ink)for(let i=0;i<5;i++){const q=[.3,.5,.4,.62,.55][i]*(1.15-ink*.25);x.fillRect((.1+i*.165)*w,(.75-q)*h,.13*w,q*h)}else for(let i=0;i<3;i++)x.fillRect(.08*w,(.81+i*.05)*h,.7*w,.018*h)}
 if(k==3){if(ink==1)x.fillRect(0,0,w,h*.5);if(ink==2)x.fillRect(0,h*.32,w,h*.4);if(ink==3)C(.5,.42,.3);if(!ink)for(let i=0;i<3;i++)x.fillRect(.1*w,(.8+i*.05)*h,(i==2?.4:.8)*w,.018*h)}}
const M=(c,r=.55,m=0)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m});
const white=M('#e9ebee',.5),white2=M('#d9dce1',.55),grey=M('#a9aeb7',.6),dark=M('#26262b',.38),black=M('#121216',.3),inner=M('#3b3a44',.75);
function canvasTex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
export function build(){
 const g=new T.Group();g.name='ComColor FT5430 (modelo conceptual)';
 const box=(p,w,h,d,x,y,z,m,r=.035)=>{const b=new T.Mesh(new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01)),m);b.position.set(x,y,z);b.castShadow=b.receiveShadow=true;p.add(b);return b};
 const F=1.13; // front plane
 // cabinet shell, left open behind the door
 box(g,.06,2.75,2.2,-1.48,2.5,0,white);box(g,2.9,2.7,.06,0,2.5,-1.1,white2);box(g,3.02,.1,2.22,0,1.15,0,white2);
 box(g,.67,2.84,2.24,1.175,2.54,0,white);box(g,.02,1.8,2.1,.83,2.0,0,inner);box(g,2.3,1.75,.04,-.32,2.05,-.95,inner);
 // side panels of the tower
 for(const [y,h] of [[3.2,1],[2.25,.75],[1.5,.6]]){box(g,.02,h,1.35,1.512,y,.2,white2,.01);box(g,.02,.16,.1,1.526,y+.15,.72,grey,.01)}
 // output tray: dark surface following the front curve
 const curve=new T.CubicBezierCurve(new T.Vector2(-1.5,3.93),new T.Vector2(-.75,3.86),new T.Vector2(-.15,3.62),new T.Vector2(.84,3.04)),pts=curve.getPoints(30);
 const s=new T.Shape();s.moveTo(pts[0].x,pts[0].y);pts.forEach(p=>s.lineTo(p.x,p.y));[...pts].reverse().forEach(p=>s.lineTo(p.x,p.y-.07));
 const tray=new T.Mesh(new T.ExtrudeGeometry(s,{depth:2.16,bevelEnabled:false}),dark);tray.position.z=-1.08;tray.castShadow=tray.receiveShadow=true;g.add(tray);
 for(let i=0;i<4;i++){const z=-.65+i*.4,rib=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts.filter((_,j)=>j>4&&j<27).map(p=>new T.Vector3(p.x,p.y+.005,z))),24,.012,6),black);g.add(rib)}
 box(g,.1,.18,2.2,-1.46,3.9,0,white);box(g,2.35,.9,.06,-.33,3.5,-1.1,white);
 // door hinged on its left edge
 const dw=white.clone();dw.transparent=true;const door=new T.Group();door.name='door';door.position.set(-1.51,0,F);g.add(door);
 const d=new T.Shape();d.moveTo(0,1.13);d.lineTo(2.34,1.13);d.lineTo(2.34,3.0);[...pts].reverse().forEach(p=>d.lineTo(p.x+1.51,p.y-.04));d.lineTo(0,1.13);
 const dm=new T.Mesh(new T.ExtrudeGeometry(d,{depth:.07,bevelEnabled:true,bevelSize:.018,bevelThickness:.018,bevelSegments:3,curveSegments:24}),dw);dm.position.z=-.03;dm.castShadow=dm.receiveShadow=true;door.add(dm);
 const lab=new T.Mesh(new T.PlaneGeometry(.72,.16),new T.MeshStandardMaterial({transparent:true,roughness:.6,map:canvasTex(720,160,(x,w,h)=>{INK.forEach((c,i)=>{x.fillStyle=c;x.fillRect(8+i*26,50,26,60)});x.fillStyle='#33313a';x.font='600 58px Archivo,sans-serif';x.fillText('ComColor FT5430',132,100)})}));lab.position.set(.5,1.3,.062);door.add(lab);
 // paper drawers
 const drawers=[];[[.945,.33,'1  A4'],[.6,.33,'2  A3']].forEach(([y,h,t],i)=>{const q=new T.Group();q.name='drawer'+(i+1);g.add(q);drawers.push(q);
  box(q,3.02,h,.08,0,y,F,white);box(q,.74,.1,.05,.02,y+h/2-.06,F+.035,grey,.02);
  box(q,2.7,.04,1.9,0,y-.12,.12,inner,.01);box(q,.04,.2,1.9,-1.35,y-.04,.12,inner,.01);box(q,.04,.2,1.9,1.35,y-.04,.12,inner,.01);
  box(q,i?1.9:1.3,.17,1.5,-.2,y-.01,.25,M('#ffffff',.9),.004);
  const l=new T.Mesh(new T.PlaneGeometry(.44,.12),new T.MeshStandardMaterial({roughness:.7,map:canvasTex(440,120,(x)=>{x.fillStyle='#fafafa';x.fillRect(0,0,440,120);x.fillStyle='#33313a';x.font='600 76px Archivo,sans-serif';x.fillText(t,34,88)})}));l.position.set(-1.16,y,F+.043);q.add(l)});
 box(g,3.02,.22,2.28,0,.31,0,white);box(g,.06,.7,2.2,-1.48,.77,0,white);box(g,.06,.7,2.2,1.48,.77,0,white);box(g,3,.7,.05,0,.77,-1.1,white);
 for(const x of [-1.3,1.2])for(const z of [-.85,.9]){const c=new T.Mesh(new T.CylinderGeometry(.1,.1,.09,24),black);c.rotation.z=Math.PI/2;c.position.set(x,.1,z);c.castShadow=true;g.add(c);box(g,.12,.1,.12,x,.2,z,dark)}
 // rear frame that carries the scanner
 box(g,.12,4.15,.22,1.6,2.2,-.85,white2);box(g,.12,.12,2.1,1.6,.16,-.1,white2);box(g,2.6,.14,.2,.35,4.27,-.85,white2);box(g,.14,.5,.2,-1.02,4.1,-.85,white2);
 // scanner and document feeder
 box(g,2.46,.44,2.1,.02,4.55,-.1,white,.05);box(g,.6,.07,.05,.04,4.77,.94,grey,.02);
 const led=new T.Mesh(new T.PlaneGeometry(.2,.05),new T.MeshBasicMaterial({color:'#2f62e0'}));led.position.set(-.95,4.66,.952);g.add(led);
 box(g,2.44,.2,2.0,.02,4.88,-.12,white,.05);box(g,.95,.5,1.96,-.725,5.16,-.14,white,.07);box(g,.5,.16,1.5,-.05,5.2,-.2,black,.04);
 const ft=box(g,1.35,.05,1.35,.6,5.2,-.2,dark,.02);ft.rotation.z=.2;const f2=box(g,1.4,.04,1.5,.52,5.02,-.15,dark,.02);f2.rotation.z=.04;box(g,.06,.12,1.2,1.2,5.4,-.2,white);
 // control panel
 const con=new T.Group();con.position.set(.87,4.0,F+.22);con.rotation.x=-.62;g.add(con);box(con,1.42,.7,.1,0,0,0,white,.09);box(con,1.34,.62,.03,0,0,.05,black,.06);
 const scr=new T.Mesh(new T.PlaneGeometry(1.26,.54),new T.MeshBasicMaterial({map:canvasTex(1260,540,(x,w,h)=>{x.fillStyle='#121216';x.fillRect(0,0,w,h);x.fillStyle='#f3f0f6';x.fillRect(150,50,620,350);['#e2127f','#f08a00','#703e9b','#00a0dc'].forEach((c,i)=>{x.fillStyle=c;x.fillRect(170+i*148,72,136,120)});x.fillStyle='#33313a';x.font='600 64px Archivo,sans-serif';x.fillText('140 ppm',180,320);x.fillStyle='#d9d6df';for(let r=0;r<4;r++)for(let c=0;c<3;c++)x.fillRect(860+c*92,50+r*74,70,50);for(let i=0;i<7;i++)x.fillRect(150+i*88,436,66,26);x.fillStyle='#00a0dc';x.fillRect(850,396,130,80);x.fillStyle='#e0487a';x.beginPath();x.arc(1080,436,46,0,7);x.fill()})}));scr.position.z=.067;con.add(scr);
 // side tray
 const st=box(g,.09,1.85,1.5,-1.68,2.55,.1,white,.04);st.rotation.z=.06;box(g,.16,1.2,1.1,-1.58,2.5,.1,inner);
 // print path: flat belt and four fixed heads
 const path=new T.Group();path.name='print path';g.add(path);
 const bc=document.createElement('canvas');bc.width=1400;bc.height=560;const bx=bc.getContext('2d'),bt=new T.CanvasTexture(bc);bt.colorSpace=T.SRGBColorSpace;bt.anisotropy=8;
 const belt=new T.Mesh(new T.PlaneGeometry(2.28,.912),new T.MeshStandardMaterial({map:bt,roughness:.85}));belt.rotation.x=-Math.PI/2;belt.position.set(-.32,1.9,.55);belt.receiveShadow=true;path.add(belt);
 box(path,2.28,.1,1.0,-.32,1.84,.55,grey,.02);for(const x of [-1.4,.74]){const c=new T.Mesh(new T.CylinderGeometry(.1,.1,1,24),grey);c.rotation.x=Math.PI/2;c.position.set(x,1.8,.55);path.add(c)}
 const HX=[0,1,2,3].map(i=>-.95+i*.36);
 HX.forEach((x,i)=>{box(path,.15,.42,1.08,x,2.27,.5,M(INK[i],.35),.02);box(path,.11,.1,1.02,x,2.03,.5,black,.01);box(path,.05,.5,.05,x,2.65,.1,grey,.01)});
 box(path,1.4,.09,.12,-.41,2.9,.1,grey,.01);
 const W=1400,H=560,px=W/2.28,hx=HX.map(x=>(x+.32+1.14)*px);
 const arts=[0,1,2,3].map(k=>canvasTex(512,724,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.globalCompositeOperation='multiply';[3,2,1,0].forEach(i=>art(x,k,i,w,h))}));
 const sheets=[];for(let i=0;i<6;i++){const m=new T.Mesh(new T.PlaneGeometry(.56,.79),new T.MeshStandardMaterial({map:arts[i%4],roughness:.9,side:T.DoubleSide}));m.rotation.order='ZYX';m.castShadow=m.receiveShadow=true;g.add(m);sheets.push(m)}
 const PPS=140/60;
 const on=(u,lift,i)=>{const p=curve.getPoint(u),q=curve.getTangent(u),m=sheets[i];m.position.set(p.x,p.y+lift,.1);m.rotation.set(-Math.PI/2,0,Math.atan2(q.y,q.x))};
 g.userData.pose=(t,open,pull)=>{
  door.rotation.y=-open*1.9;const o=1-Math.max(0,Math.min(1,(open-.35)/.6));dw.opacity=o;lab.material.opacity=o;door.visible=o>.01;dm.castShadow=o>.5;drawers[0].position.z=pull*1.25;drawers[1].position.z=pull*.62;
  if(open>.01){const w=.56*px,h=.79*px,p=w*1.19,pos=t*PPS,f=pos-Math.floor(pos),top=(H-h)/2;bx.globalCompositeOperation='source-over';bx.fillStyle='#565462';bx.fillRect(0,0,W,H);
   for(let i=-1;i<W/p+1;i++){const X=(i+f)*p,id=((i-Math.floor(pos))%4+4)%4;bx.fillStyle='#fff';bx.fillRect(X,top,w,h);
    [3,2,1,0].forEach(k=>{const b=hx[k];if(X+w<=b)return;bx.save();bx.beginPath();bx.rect(Math.max(X,b),top,X+w-Math.max(X,b),h);bx.clip();bx.translate(X,top);bx.globalCompositeOperation='multiply';art(bx,id,k,w,h);bx.restore()})}bt.needsUpdate=true}
  // delivered sheets slide down the tray and stop against the tower
  const pos=t*PPS,n=Math.floor(pos),f=pos-n;
  for(let i=0;i<6;i++){const age=((n-i)%6+6)%6;const e=1-Math.pow(1-Math.min(1,(age+f)/1.6),3);on(.2+.6*e,.03+(5-age)*.006+(1-e)*.12,i)}
 };
 g.userData.pose(0,0,0);return g}
const L=(a,b,k)=>a+(b-a)*k,E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
// yaw, pitch, distance, look-at height, look-at x, door, drawers
const V=[[.62,.2,13.2,2.72,0,0,0],[.16,.34,9.6,2.5,-.15,1,0],[.66,.42,13.4,2.35,0,0,1]];
export function mount(cv){
 const r=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true,preserveDrawingBuffer:true});r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=.86;
 const sc=new T.Scene();sc.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.5;
 const k=new T.DirectionalLight('#ffffff',2.3);k.position.set(-4,9,7);k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-4,right:4,top:6,bottom:-4,near:1,far:22});k.shadow.bias=-.0004;k.shadow.normalBias=.02;k.shadow.radius=7;sc.add(k);
 const rim=new T.DirectionalLight('#d9b8ff',1.3);rim.position.set(6,5,-5);sc.add(rim);
 const m=build();sc.add(m);const fl=new T.Mesh(new T.PlaneGeometry(40,40),new T.ShadowMaterial({opacity:.26,color:'#16042a'}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sc.add(fl);
 const cam=new T.PerspectiveCamera(28,1,.1,80);let w=0,h=0;
 return{model:m,render(t,p,drag=0){const W=cv.clientWidth,H=cv.clientHeight;if(W!==w||H!==h){w=W;h=H;r.setPixelRatio(Math.min(devicePixelRatio||1,2));r.setSize(W,H,false)}
  const a=Math.min(1,Math.floor(p)),v=V[a].map((x,i)=>L(x,V[a+1][i],E(p-a))),nar=W<900;cam.aspect=W/H;
  const yaw=v[0]+drag+Math.sin(t*.45)*.045,D=v[2]*(nar?Math.max(1,.92/cam.aspect)*1.0:1);
  cam.position.set(v[4]+Math.sin(yaw)*Math.cos(v[1])*D,v[3]+Math.sin(v[1])*D,Math.cos(yaw)*Math.cos(v[1])*D);cam.lookAt(v[4],v[3],0);
  if(nar)cam.setViewOffset(W,H,0,-H*.2,W,H);else cam.setViewOffset(W,H,-W*.2,0,W,H);
  m.userData.pose(t,v[5],v[6]);r.render(sc,cam)}}}
export async function glb(){const m=build();m.scale.setScalar(.375);const b=await new GLTFExporter().parseAsync(m,{binary:true});return b}
