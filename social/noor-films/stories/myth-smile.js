// Myth or Truth: a camel that peeks over a wall, a calf that grows up, and the first mosque at dawn.
import kit from './kit.js';
export default A=>{const K=kit(A),{T,g,cl,sm,out,back,mix,rad,C,rnd,tex,M,box,cam,F,L,btns,cir,G,grp,INK,CREAM,hex,at,k,e,b,on,since,now,qq,mesh,ball,cyl,lathe,turned,tube,rod,ex,rr,slab,P_,gold,steel,iron,DS,GL,flatOn,G_,limb,px,shot,W,lb,chip,stamp,bub,vs,verse,steam,dust,write,wood,X,bake,proto,many,flick,sway,camelLife,drift,grow,finish}=K;
 // a camel behind a wall; u: how far its head is up
 {const m=grp('w');X.sand(m,'#F2C98E',1);const w=M('#D98C5F');box(9,1.25,.35,w,0,.62,-1.0,m);box(9.1,.12,.45,M('#B8693F'),0,1.28,-1.0,m);for(let i=0;i<7;i++){const q=box(.5,.03,.02,M('#C97A4E'),-3+i*1.0+(i%2)*.2,.35+(i%3)*.28,-.815,m)}const c=m.userData.c=G_(m,1.15,0,-1.95,Math.PI);X.camel(c,{c:'#D9A56C'});m.userData.k=c.children[0]}
 const peek=(u,turn=0)=>{const c=G.w.userData.c,k_=G.w.userData.k;c.position.y=mix(-1.65,-.28,u);camelLife(k_,{turn});c.position.x=1.55};
 // the calf: small, then a full camel; its saddle does not change size
 {const m=grp('c');X.sand(m,'#EBC08A',1);const o=m.userData.o=G_(m,-.15,0,0);m.userData.k=X.camel(o,{c:'#D9A56C'});const s=m.userData.s=G_(m);X.saddle(s,'#A5263F','#F2B53C');const b_=m.userData.b=G_(m,-1.75,0,.55,.35);m.userData.y=X.camel(b_,{c:'#E9C08E'});b_.scale.setScalar(.42);for(const[x,z,q]of[[-2.6,-1.2,.32],[2.6,-.8,.26]])X.rock(m,x,z,q,'#B98A5C')}
 // g: 0 a calf under a saddle too big for it, 1 a grown camel; d: how far it has sat down
 const calf=(g_,d=0,sh=0)=>{const u=G.c.userData,t=now(),S=mix(.60,1,g_),w=.03*sh*Math.sin(t*38);u.o.scale.setScalar(S);u.o.position.set(-.15*S,-.62*S*d,0);u.o.rotation.z=w;camelLife(u.k,{turn:.4*(1-g_),nod:-.12*(1-g_)});u.s.scale.setScalar(mix(.92,1.05,g_));u.s.position.set(-.15*S+.02,(1.60*S-.62*S*d)+mix(.10,.02,g_),0);u.s.rotation.z=w*1.4+.05*(1-g_)};
 const WB=[-1.0,0,-1.2,2.1,2.35,.5];
 shot(0,{bg:'#8FD0E0',on:['w'],from:[-3,6,4],floor:false,box:WB,az:[-14,-4],el:[8,9],y0:600,x0:80,x1:1000,dur:7,act:()=>{peek(.70+.30*Math.cos(now()*2.1),.5*Math.sin(now()*1.4))},say:()=>W(222,130,'SERIOUS PEOPLE<br>DO NOT JOKE.','0.0 serious')});
 shot('0.1',{...X.place('vil',{y0:600}),say:()=>W(222,150,'HE MADE JOKES?','0.1 jokes.')},'turn');
 shot('0.2',{...X.place('vil',{bg:'#F2B53C',y0:330,y1:950,az:[8,-6]}),say:()=>btns(k('0.2 myth,',.35),1010,.5+.5*Math.sin(qq()*9))},'turn');
 shot('1.0',{...X.place('vil'),say:()=>on('1.1')?bub(372,'“I will put you on the child of a camel.”','1.1 i',CREAM,'#1F6E68',76,72):W(372,130,'THE MAN NEEDED<br>A RIDE.','1.0 ride.')},'open',[540,900]);
 const CB=[-1.1,0,-.7,1.05,1.5,.7],GB=[-2.2,0,-.8,1.75,2.65,.9];
 shot('2.0',{bg:'#F2853C',on:['c'],from:[-3,6,4],floor:false,box:CB,az:[-12,8],el:[8,10],y0:700,x0:110,x1:970,dur:7,act:()=>{G.c.userData.b.visible=false;calf(0,.75*e('2.1 -.2',.7),on('2.1 -.2')?0:1)},say:()=>bub(372,'“What do I do with that?”','2.0 what',CREAM,INK,78,74)},'turn');
 shot('3.0',{bg:'#A9DCC3',on:['c'],from:[-3,6,4],floor:false,box:[CB,GB],k:()=>e('3.1 is -.3',1.4),az:[10,-6],el:[8,9],y0:[700,700],x0:[110,50],x1:[970,1030],dur:7,act:()=>{G.c.userData.b.visible=true;const z=back(k('3.1 is -.3',1.2));calf(z,.75*(1-e('3.0',.5)));const u=G.c.userData;const w=k('3.1 child -.4',1.0);u.b.position.x=mix(-4.4,-1.62,out(w));camelLife(u.y,{neck:.05*Math.sin(w*20)*(1-w),nod:.15,turn:-.2})},say:()=>bub(362,'“Is there any camel that is not the child of a camel?”','3.1 is',CREAM,'#1F6E68',66,60)},'open',[540,900]);
 shot('4.0',{...X.place('vil',{bg:'#F7B5BE',az:[12,4]}),say:()=>stamp(570,'4.0 truth.','TRUTH')},'down');
 shot('4.1',{...X.place('oas'),say:()=>on('4.3 true.')?W(362,122,'EVEN THE JOKE<br>WAS TRUE.','4.3 even'):on('4.3')?'':on('4.2')?bub(385,'“I only say what is true.”','4.2 i',CREAM,'#1F6E68',78,80):bub(385,'“You joke with us!”','4.1 you',CREAM,INK,84,80)},'turn');
 shot('5.0',{...X.place('vil',{bg:'#A9DCC3',az:[-16,-4],el:[14,10]}),say:()=>W(372,130,'ALWAYS SMILING.','5.0 smiling.')},'open',[540,900]);
 shot('5.1',{...X.place('mos',{bg:'#F7A56E',from:[4,3,4]}),say:()=>on('5.3')?W(372,130,'HE SAT, AND SMILED.','5.3 smiled.'):on('5.2')?W(372,130,'THEY LAUGHED.','5.2 laughed.'):lb('After the dawn prayer','بعد صلاة الفجر','5.1 dawn',450)},'turn');
 return finish('The Prophet ﷺ made jokes.',[5,3])};
