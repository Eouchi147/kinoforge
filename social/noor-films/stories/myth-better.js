// Myth or Truth: a gold throne among plain chairs, palms outside the city where a freed slave led the prayer, and a scale that stays level.
import kit from './kit.js';
export default A=>{const K=kit(A),{T,g,cl,sm,out,back,mix,rad,C,rnd,tex,M,box,cam,F,L,btns,cir,G,grp,INK,CREAM,hex,at,k,e,b,on,since,now,qq,mesh,ball,cyl,lathe,turned,tube,rod,ex,rr,slab,P_,gold,steel,iron,DS,GL,flatOn,G_,limb,px,shot,W,lb,chip,stamp,bub,vs,verse,steam,dust,write,wood,X,bake,proto,many,flick,sway,camelLife,drift,grow,finish}=K;
 const OL='#1F6E68',SAND='#F2CB92',WOOD=['#A5623A','#8A4B2C','#B8743C','#96592B'];
 {const m=grp('ch');m.userData.c=[0,1,2,3,4].map(i=>{const o=X.chair(m,WOOD[i%4]);o.position.x=(i-2)*.80;return o});const t=m.userData.t=X.chair(m,'#F2B53C');t.scale.setScalar(1.28);const cu=slab(.50,.48,.10,.06,M('#A5263F'),t,0,.60,0);cu.rotation.x=-Math.PI/2;for(const s of[-1,1])ball(.055,gold(),t,s*.205,1.20,-.30);const q=m.userData.f=many(m,new T.CircleGeometry(.05,5),90);q.material=new T.MeshLambertMaterial({color:'#F2B53C',side:T.DoubleSide,emissive:'#7A4A00',emissiveIntensity:.25})}
 // u: the gold falls off the throne and leaves one more plain chair
 const chairs=(u)=>{const m=G.ch.userData,r=rnd(5);m.c.forEach((o,i)=>o.visible=i!=2||u>=.5);m.t.visible=u<.5;m.f.visible=u>0;for(let i=0;i<90;i++){const a=r()*6.283,x=(r()-.5)*.6,y=.3+r()*1.2,z=(r()-.5)*.5,q=cl(u*1.7-r()*.5),Y=Math.max(.012,y-q*q*2.2);m.f.userData.put(i,x*(1+q*1.5),Y,z+.05+q*.5*Math.cos(a),a+q*5*(Y>.02),1,Y>.02?a+q*9:-Math.PI/2,0)}};
 // two pairs on one scale
 {const m=grp('sc');const s=m.userData.b=X.balance(m);X.sandals(s.userData.h[0],0,.06,Math.PI,'#22356F','#F2B53C',1.35);const p=X.sandals(s.userData.h[1],0,.06,Math.PI,'#A5402A','#F1E3C2',1.35)}
 {const m=grp('q');m.userData.b=X.quran(m,['إِنَّآ أَنزَلْنَٰهُ','قُرْءَٰنًا عَرَبِيًّۭا','لَّعَلَّكُمْ تَعْقِلُونَ'],'سورة يوسف',OL,100,215)}
 // the plain of tents
 {const m=grp('mina');X.sand(m,'#EBC38C');const g_=proto(o=>X.tent(o,0,0,1,0,'#FFF8E8','#7A4326')),q=many(m,g_,190),r=rnd(3);let i=0;for(let z=0;z<19;z++)for(let x=0;x<10;x++)q.userData.put(i++,(x-4.5)*1.55+(z%2)*.7+(r()-.5)*.2,0,1.5-z*1.75+(r()-.5)*.2,(r()-.5)*.16,.62)}
 const CH=[-1.95,0,-.5,1.95,1.55,.4];
 shot(0,{bg:'#C9472B',on:['ch'],box:[[-.75,0,-.5,.75,1.62,.4],CH],k:()=>e('0.0 rest -.2',1.0),az:[-24,-6],el:[10,8],y0:[560,650],x0:[200,30],x1:[880,1050],dur:1.6,act:()=>chairs(0),say:()=>on('0.0 rest')?W(222,170,'THE REST?<br>GUESTS.','0.0 rest',CREAM):W(222,150,'A REAL MUSLIM<br>IS AN ARAB?',0,CREAM)});
 shot('0.1',{bg:'#F2B53C',on:['ch'],box:CH,az:[14,-4],el:[14,10],y0:()=>on('0.2')?330:480,y1:960,x0:30,x1:1050,act:()=>chairs(0),say:()=>on('0.2')?btns(k('0.2 myth',.35),1010,.5+.5*Math.sin(qq()*9)):W(200,130,'SOME SAY IT.<br>SOME FEEL IT.','0.1 some')},'turn');
 shot('1.0',{...X.place('dun'),say:()=>on('1.1')?lb('The Prophet ﷺ is not here yet','لم يصل النبي ﷺ بعد','1.1 the',440):W(372,120,'THEY LEFT HOME<br>FOR GOD.','1.0 left')},'open',[540,900]);
 shot('1.2',{...X.place('mos'),say:()=>W(372,130,'WHO STANDS<br>IN FRONT?','1.2 stand')},'turn');
 shot('2.0',{...X.place('vil',{bg:'#F7C08F',az:[14,0]}),say:()=>lb('From the proudest Arab families','من أشرف بيوت العرب','2.0 there',450)},'in');
 shot('2.1',{...X.place('oas'),say:()=>on('2.2 knew')?W(362,112,'SALIM KNEW MORE<br>OF THE QUR’AN.','2.2 knew'):[W(362,116,'A FREED SLAVE.','2.1 freed'),lb('Salim, from Persia','سالم، من فارس','2.1 persian.',560)]},'turn');
 shot('3.0',{bg:'#A9DCC3',on:['q'],box:[-1.1,0,-.75,1.1,1.0,.75],az:[-22,-10],el:[34,42],y0:690,x0:130,x1:950,act:()=>G.q.userData.b.userData.open(e('3.0 -.1',.9)),say:()=>[W(372,124,'AN ARAB PROPHET.','3.0 prophet'),W(500,124,'AN ARABIC BOOK.','3.0 qur')]},'open',[540,900]);
 shot('3.2',{bg:'#C9B6E4',on:['sc'],box:[-1.65,0,-.6,1.65,2.25,.6],az:[-14,8],el:[8,12],y0:660,x0:70,x1:1010,act:()=>{const t=since('3.2');G.sc.userData.b.userData.tip(.16*Math.exp(-t*.7)*Math.cos(t*2.6))},say:()=>on('3.4')?'':W(362,118,'NO ARAB IS BETTER.<br>NO NON-ARAB IS.','3.2 better')},'turn');
 shot('3.4',{bg:'#F59AAE',on:['mina'],box:[[-2.2,0,-2,2.2,.9,2.2],[-6,0,-22,6,.9,2.4]],az:[-6,10],el:[10,17],y0:600,y1:1150,x0:-40,x1:1120,dur:4,say:()=>W(372,112,'ONLY HOW MUCH YOU<br>KEEP GOD IN MIND.','3.4 much')},'up');
 shot('4.0',{...X.place('eve'),say:()=>on('4.2')?W(362,104,'A PERSIAN TEACHING ARABS<br>A BOOK IN ARABIC.','4.2 persian',CREAM):on('4.1 freed')?lb('Salim','سالم','4.1 freed',460,540,'font-size:66px'):W(372,140,'LEARN FROM FOUR.','4.0 four',CREAM)},'left');
 shot('5.0',{bg:'#F2B53C',on:['ch'],box:[-.75,0,-.5,.75,1.62,.6],az:[-20,-10],el:[10,12],y0:640,x0:200,x1:880,act:()=>chairs(cl(k('5.0 myth. -.3',1.5))),say:()=>on('5.0 myth.')?stamp(482,'5.0 myth.','MYTH',190):W(362,112,'BORN BETTER?','5.0 better,')},'down');
 shot('5.1',{bg:'#A9DCC3',on:['ch'],box:CH,az:[-34,-12],el:[14,10],y0:640,x0:40,x1:1040,act:()=>{chairs(1);G.ch.userData.f.visible=false},say:()=>W(372,132,'NO GUESTS<br>IN THIS HOUSE.','5.1 no')},'open',[540,900]);
 return finish('Arabs are better Muslims.',[5,1])};
