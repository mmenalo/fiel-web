"""Tri futuristične varijante početne (po uzoru na principe leoautomize.tech, u Fielovim bojama).
Pokretanje: python3 dizajn/futur/build.py  → dizajn/futur/out/"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
from logo import logo  # noqa: E402
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)

LOGO_DARK = logo("#eef2f7", "#8fa1ba", "#d9ad52", title="Fiel Node d.o.o.")
LOGO_LIGHT = logo("#1f3550", "#7c8da6", "#c79a3a", title="Fiel Node d.o.o.")

ROOMS = [("boravak", "DNEVNI BORAVAK", 20, 20, 300, 220), ("kuhinja", "KUHINJA", 320, 20, 140, 220),
         ("terasa", "TERASA", 460, 20, 120, 220), ("spavaca", "SPAVAĆA", 20, 240, 220, 160),
         ("ulaz", "ULAZ", 240, 240, 140, 160), ("kupaonica", "KUPAONICA", 380, 240, 200, 160)]

def plan():
    g = ""
    for k, n, x, y, w, h in ROOMS:
        g += (f'<g class="room" data-room="{k}" tabindex="0" role="button" aria-pressed="false" aria-label="{n.capitalize()}: svjetlo">'
              f'<rect class="floor" x="{x}" y="{y}" width="{w}" height="{h}"/>'
              f'<rect class="glow" x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sjaj)"/>'
              f'<text x="{x+14}" y="{y+24}">{n}</text><circle class="bulb" cx="{x+w/2}" cy="{y+h/2}" r="5"/></g>')
    furn = ('<g class="furn"><rect x="50" y="170" width="170" height="44" rx="6"/><rect x="50" y="130" width="40" height="40" rx="6"/>'
            '<rect x="230" y="90" width="64" height="40" rx="4"/><rect x="336" y="40" width="108" height="30"/><rect x="350" y="120" width="80" height="70" rx="35"/>'
            '<rect x="40" y="280" width="120" height="100" rx="6"/><rect x="480" y="60" width="80" height="50" rx="4"/>'
            '<rect x="420" y="330" width="130" height="50" rx="20"/><rect x="400" y="262" width="40" height="40" rx="20"/></g>')
    walls = ('<g class="walls"><path d="M20 20H580V400H20Z"/><path d="M320 20V110M320 160V240M460 20V240M20 240H120M170 240H300M340 240H580M240 240V400M380 240V300M380 350V400"/></g>'
             '<path class="door-out" d="M290 400H330"/>')
    return ('<svg class="plan-svg" viewBox="0 0 600 420" aria-label="Tlocrt stana: kliknite prostoriju da upalite svjetlo">'
            '<defs><radialGradient id="sjaj" cx="50%" cy="50%" r="65%"><stop offset="0" stop-color="#f3c66b" stop-opacity=".95"/>'
            '<stop offset=".55" stop-color="#d9ad52" stop-opacity=".35"/><stop offset="1" stop-color="#d9ad52" stop-opacity="0"/></radialGradient></defs>'
            f'{g}{furn}{walls}</svg>')

APP = f"""<div class="app" id="app">
  <div class="app-top"><div><b id="pozdrav">Dobra večer</b><small id="brojac">3 od 6 prostorija upaljeno</small></div><span class="pill">21,5 °C</span></div>
  <div class="plan">{plan()}</div>
  <div class="scenes" role="group" aria-label="Scene">
    <button data-scene="dan">Dan</button><button data-scene="vecer" class="on">Večer</button><button data-scene="film">Film</button><button data-scene="noc">Laku noć</button><button data-scene="odlazak">Odlazak</button>
  </div>
  <div class="chips"><span id="alarm"><i></i>Alarm isključen</span><span><i class="ok"></i>Radi lokalno</span></div>
  <p class="hint">Kliknite prostoriju ili scenu</p>
</div>"""

JS = """
(function(){
  var app=document.getElementById('app'); if(!app) return;
  var rooms=[].slice.call(app.querySelectorAll('.room'));
  var S={dan:['boravak','kuhinja'],vecer:['boravak','kuhinja','ulaz'],film:['boravak'],noc:['ulaz'],odlazak:[]};
  function count(){var n=rooms.filter(function(r){return r.classList.contains('on')}).length;
    app.querySelector('#brojac').textContent=n+' od '+rooms.length+' prostorija upaljeno';}
  function set(r,on){r.classList.toggle('on',on);r.setAttribute('aria-pressed',on);}
  function scene(k){rooms.forEach(function(r){set(r,S[k].indexOf(r.dataset.room)>-1)});
    app.classList.toggle('dim',k==='film');
    var a=app.querySelector('#alarm');a.classList.toggle('armed',k==='odlazak'||k==='noc');
    a.lastChild.textContent=(k==='odlazak'?'Alarm uključen':k==='noc'?'Alarm noćni način':'Alarm isključen');
    app.querySelector('#pozdrav').textContent={dan:'Dobar dan',vecer:'Dobra večer',film:'Film',noc:'Laku noć',odlazak:'Kuća je zaključana'}[k];
    [].forEach.call(app.querySelectorAll('[data-scene]'),function(b){b.classList.toggle('on',b.dataset.scene===k)});count();}
  rooms.forEach(function(r){function t(){set(r,!r.classList.contains('on'));count();}
    r.addEventListener('click',t);r.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t();}});});
  [].forEach.call(app.querySelectorAll('[data-scene]'),function(b){b.addEventListener('click',function(){scene(b.dataset.scene)})});
  scene('vecer');
  var reveal=document.querySelector('.reveal');
  if(reveal){var w=reveal.textContent.trim().split(/\\s+/);reveal.innerHTML=w.map(function(x){return '<span>'+x+'</span> '}).join('');
    var sp=[].slice.call(reveal.querySelectorAll('span'));
    function onS(){var r=reveal.getBoundingClientRect(),vh=innerHeight,p=Math.min(1,Math.max(0,(vh*.85-r.top)/(r.height+vh*.35)));
      var k=Math.round(p*sp.length);sp.forEach(function(s,i){s.classList.toggle('lit',i<k)});}
    addEventListener('scroll',onS,{passive:true});onS();}
})();
"""

PARTICLES = """
(function(){
  var c=document.getElementById('cestice'); if(!c) return;
  var x=c.getContext('2d'),W,H,dpr=Math.min(devicePixelRatio||1,2),N=innerWidth<700?380:900,P=[],t=0,mode=0;
  function house(i){var s=Math.min(W,H)*.34,cx=W*.5,cy=H*.52,u=i/N*5,f=u%1,seg=Math.floor(u);
    var pts=[[-1,1,1,1],[1,1,1,-.2],[1,-.2,0,-1],[0,-1,-1,-.2],[-1,-.2,-1,1]][seg]||[-1,1,1,1];
    return [cx+s*(pts[0]+(pts[2]-pts[0])*f)+(Math.random()-.5)*6, cy+s*(pts[1]+(pts[3]-pts[1])*f)+(Math.random()-.5)*6];}
  function sphere(i){var a=i*2.399,r=Math.sqrt(i/N),R=Math.min(W,H)*.42;return [W*.5+Math.cos(a)*r*R,H*.5+Math.sin(a)*r*R*.95];}
  function resize(){W=c.clientWidth;H=c.clientHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);}
  resize();addEventListener('resize',resize);
  for(var i=0;i<N;i++){var p=sphere(i);P.push({x:p[0],y:p[1],h:i,g:Math.random()<.18});}
  addEventListener('scroll',function(){mode=scrollY>innerHeight*.35?1:0},{passive:true});
  (function f(){t+=.004;x.clearRect(0,0,W,H);
    for(var i=0;i<N;i++){var p=P[i],T=mode?house(i):sphere(i);
      var a=t+i*.0021,ox=Math.cos(a*3+i)*3,oy=Math.sin(a*2+i)*3;
      if(!mode){var dx=T[0]-W/2,dy=T[1]-H/2,ca=Math.cos(t),sa=Math.sin(t);T=[W/2+dx*ca-dy*sa*.15,H/2+dy+dx*sa*.15];}
      p.x+=(T[0]+ox-p.x)*.04;p.y+=(T[1]+oy-p.y)*.04;
      x.fillStyle=p.g?'rgba(217,173,82,.9)':'rgba(190,205,228,.55)';x.fillRect(p.x,p.y,p.g?1.8:1.3,p.g?1.8:1.3);}
    requestAnimationFrame(f);})();
})();
"""

THREE_FX = """
(function(){
  if(!window.THREE) return;
  var mob=innerWidth<700, N=mob?4200:10000, cv=document.getElementById('fx'), r=null;
  try{r=new THREE.WebGLRenderer({canvas:cv,alpha:true,antialias:false});}catch(e){r=null;}
  if(!r||!r.getContext()){r=(function(){var x=cv.getContext('2d'),d=Math.min(devicePixelRatio||1,2),W=1,H=1;return {setPixelRatio:function(){},setSize:function(w,h){W=w;H=h;cv.width=w*d;cv.height=h*d;},
    render:function(){x.setTransform(d,0,0,d,0,0);x.clearRect(0,0,W,H);x.globalCompositeOperation='lighter';var P=pts,a=P.geometry.attributes.position.array,c=P.geometry.attributes.color.array,s=P.scale.x,cy=Math.cos(P.rotation.y),sy=Math.sin(P.rotation.y),cx=Math.cos(P.rotation.x),sx2=Math.sin(P.rotation.x),f=H/2/Math.tan(25*Math.PI/180),px=P.position.x,py=P.position.y;
      for(var i=0;i<N;i++){var X=a[i*3]*s,Y=a[i*3+1]*s,Z=a[i*3+2]*s,X1=X*cy+Z*sy,Z1=-X*sy+Z*cy,Y1=Y*cx-Z1*sx2,Z2=Y*sx2+Z1*cx;X1+=px;Y1+=py;var zc=7-Z2;if(zc<.3)continue;var k=f/zc,u=W/2+X1*k,v=H/2-Y1*k;if(u<0||v<0||u>W||v>H)continue;
        x.fillStyle='rgba('+(c[i*3]*255|0)+','+(c[i*3+1]*255|0)+','+(c[i*3+2]*255|0)+',.85)';x.fillRect(u,v,1.6,1.6);}}};})();}
  r.setPixelRatio(Math.min(devicePixelRatio,mob?1.5:2));
  var sc=new THREE.Scene(), cam=new THREE.PerspectiveCamera(50,1,.1,100); cam.position.z=7;
  function size(){r.setSize(innerWidth,innerHeight,false);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();}
  size(); addEventListener('resize',size);
  function R(){return Math.random()*2-1}
  function edges(E,i){var e=E[i%E.length],t=Math.random();return [e[0]+(e[3]-e[0])*t+R()*.02,e[1]+(e[4]-e[1])*t+R()*.02,e[2]+(e[5]-e[2])*t+R()*.02];}
  var HOUSE=(function(){var b=[[-1,-1,-1],[1,-1,-1],[1,-1,1],[-1,-1,1],[-1,.5,-1],[1,.5,-1],[1,.5,1],[-1,.5,1]],E=[],P=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
    P.forEach(function(q){E.push(b[q[0]].concat(b[q[1]]))});
    [[-1,.5,-1,0,1.4,-1],[1,.5,-1,0,1.4,-1],[-1,.5,1,0,1.4,1],[1,.5,1,0,1.4,1],[0,1.4,-1,0,1.4,1]].forEach(function(e){E.push(e)});return E;})();
  var SHIELD=(function(){var E=[],pts=[];for(var a=0;a<=20;a++){var t=a/20;pts.push([-1+2*t,1.1-.15*Math.sin(t*Math.PI),0]);}
    for(var k=0;k<=20;k++){var u=k/20;pts.push([1-u, 1.1-2.6*u*u*.4-1.5*u ,0]);}
    for(var j=0;j<=20;j++){var v=j/20;pts.push([0-v,-1.5+1.5*v+ (1.1-.6-(-1.5))*0 ,0]);}
    return pts;})();

  var P=[];
    function seg(a,b,w,c){P.push({w:w,c:c,f:function(){var t=Math.random();return [a[0]+(b[0]-a[0])*t+R()*.012,a[1]+(b[1]-a[1])*t+R()*.012,a[2]+(b[2]-a[2])*t+R()*.012];}});}
    function L(a,b){return Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]);}
    function line(a,b,d,c){seg(a,b,L(a,b)*d,c);}
    function box(x0,x1,y0,y1,z0,z1,d,c){var v=[[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1],[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]];
      [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(function(e){line(v[e[0]],v[e[1]],d,c);});}
    function rect(x0,x1,y0,y1,z,d,c){line([x0,y0,z],[x1,y0,z],d,c);line([x1,y0,z],[x1,y1,z],d,c);line([x1,y1,z],[x0,y1,z],d,c);line([x0,y1,z],[x0,y0,z],d,c);}
    function ring(cx,cy,z,r,w,c){P.push({w:w,c:c,f:function(){var a=Math.random()*6.283;return [cx+Math.cos(a)*r,cy+Math.sin(a)*r,z+R()*.01];}});}
    function area(w,c,f){P.push({w:w,c:c,f:f});}
    function rnd(a,b){return a+Math.random()*(b-a);}
    function done(){var tot=0;P.forEach(function(p){tot+=p.w;});var acc=0;P.forEach(function(p){acc+=p.w/tot;p.e=acc;});var o=P;P=[];return o;}
  var COMP={};
  COMP.villa=function(){var G=-1.2;
    /* prizemlje, kat na prepust, ravni krov */
    box(-2.2,.4,G,-.35,-1.6,-.2,1,'w');
    box(-1.5,1.35,-.35,.42,-1.85,-.5,1,'w');
    box(-1.62,1.48,.42,.52,-1.97,-.4,.7,'w');
    /* staklene stijene sa svjetlom */
    area(2.4,'g',function(){return [rnd(-2.05,.25),rnd(G+.05,-.42),-.2-Math.random()*.6];});
    area(1.8,'g',function(){return [rnd(-1.35,1.2),rnd(-.28,.36),-.5-Math.random()*.6];});
    for(var x=-2.05;x<.3;x+=.47)line([x,G,-.2],[x,-.35,-.2],.5,'w');
    for(var x2=-1.35;x2<1.25;x2+=.43)line([x2,-.35,-.5],[x2,.42,-.5],.5,'w');
    /* balkon ograda (staklo) */
    line([-1.5,-.12,-.5+.001],[1.35,-.12,-.5],.4,'w');
    /* bazen */
    var px0=.75,px1=2.65,pz0=-1.5,pz1=.05;
    box(px0,px1,G-.06,G,pz0,pz1,.9,'w');
    area(3.4,'b',function(){var x=rnd(px0+.05,px1-.05),z=rnd(pz0+.05,pz1-.05);return [x,G-.03+Math.sin(x*7+z*5)*.015,z];});
    /* drvena terasa uz bazen */
    for(var k=0;k<6;k++)line([.45,G+.01,-1.5+k*.3],[.72,G+.01,-1.5+k*.3],.4,'s');
    /* dvorište: trava, staza i ograda */
    area(3,'n',function(){var x,z;do{x=rnd(-3,3);z=rnd(-2.2,2.1);}while((x>-2.25&&x<.45&&z>-1.65&&z<-.15)||(x>.7&&x<2.7&&z>-1.55&&z<.1)||(z>.45&&z<1.75&&x>-2.2&&x<1.4));return [x,G,z];});
    line([-2.2,G,.45],[1.4,G,.45],.35,'s');line([-2.2,G,1.75],[1.4,G,1.75],.35,'s');
    line([-3,G+.2,2.1],[-.6,G+.2,2.1],.3,'s');line([.9,G+.2,2.1],[3,G+.2,2.1],.3,'s');
    [-3,-1.8,-.6,.9,2,3].forEach(function(x){line([x,G,2.1],[x,G+.2,2.1],.4,'s');});
    /* stabla */
    [[-2.7,-1.9,.42],[2.85,-1.9,.38],[-2.75,.9,.34],[2.8,1.2,.3]].forEach(function(t){
      line([t[0],G,t[1]],[t[0],G+.5,t[1]],.5,'s');
      area(t[2]*2.6,'t',function(){var y=1-2*Math.random(),r=Math.sqrt(1-y*y),a=Math.random()*6.283,s=t[2]*(.85+Math.random()*.15);return [t[0]+Math.cos(a)*r*s,G+.5+t[2]+y*s,t[1]+Math.sin(a)*r*s];});});
    /* auti */
    function car(cx,cz,len,wid,sp){var x0=cx-len/2;
      function X(u){return x0+u*len;}
      function belt(u){return G+.24-.07*u-(u>.9?(u-.9)*.6:0)-(u<.06?(.06-u)*.8:0);}
      function roof(u){return G+.24+sp*Math.sin(Math.PI*(u-.3)/.42);}
      [-1,1].forEach(function(sd){var z=cz+sd*wid/2;
        area(.55,'c',function(){var u=Math.random();return [X(u),G+.07,z];});
        area(.7,'c',function(){var u=Math.random();return [X(u),belt(u),z];});
        area(.45,'c',function(){var u=rnd(.3,.72);return [X(u),roof(u),z*0.82+cz*0.18];});
        [.18,.82].forEach(function(u){area(.32,'w',function(){var a=Math.random()*6.283;return [X(u)+Math.cos(a)*.1,G+.1+Math.sin(a)*.1,z];});});
        area(.05,'g',function(){return [X(1)-.01,G+.17+R()*.02,z-sd*.05+R()*.03];});
        area(.05,'r',function(){return [X(0)+.01,G+.2+R()*.02,z-sd*.05+R()*.03];});});
      area(.35,'c',function(){var u=rnd(.32,.7);return [X(u),roof(u),rnd(cz-wid*.41,cz+wid*.41)];});
      area(.2,'c',function(){return [X(1),rnd(G+.07,belt(1)),rnd(cz-wid/2,cz+wid/2)];});
      area(.2,'c',function(){return [X(0),rnd(G+.07,belt(0)),rnd(cz-wid/2,cz+wid/2)];});}
    car(-1.35,1.1,1.2,.5,.12);car(.55,1.12,1.25,.52,.16);return done();};
  COMP.blind=function(){var W=1.45,top=1.45,bot=-1.6,down=-.15;
    box(-W-.12,W+.12,top,top+.38,-.2,.2,1.2,'w');
    area(.9,'s',function(){return [rnd(-W-.12,W+.12),rnd(top,top+.38),.2];});
    [-1,1].forEach(function(sd){line([sd*W,top,.05],[sd*W,bot,.05],.9,'w');line([sd*(W+.1),top,.05],[sd*(W+.1),bot,.05],.9,'w');line([sd*W,bot,.05],[sd*(W+.1),bot,.05],.9,'w');});
    for(var y=top-.02;y>down;y-=.13){line([-W,y,.05],[W,y,.05],1,'c');line([-W,y-.045,.07],[W,y-.045,.07],.45,'s');}
    line([-W,down,.06],[W,down,.06],1.4,'w');line([-.25,down-.03,.08],[.25,down-.03,.08],1.2,'g');
    rect(-W,W,bot,down,-.08,.8,'w');line([0,bot,-.08],[0,down,-.08],.8,'w');
    area(3.2,'g',function(){return [rnd(-W+.04,W-.04),rnd(bot+.04,down-.04),-.1-Math.random()*.5];});
    line([-W-.25,bot,.25],[W+.25,bot,.25],.9,'w');line([-W-.25,bot,.25],[-W-.25,bot,-.1],.9,'w');line([W+.25,bot,.25],[W+.25,bot,-.1],.9,'w');
    return done();};
  COMP.door=function(){var W=.95,H=1.95,z=0;
    rect(-W-.12,W+.12,-H,H+.12,z,1,'w');rect(-W,W,-H,H,z+.03,1,'c');
    rect(-W+.22,W-.22,.25,H-.25,z+.05,.7,'s');rect(-W+.22,W-.22,-H+.25,-.25,z+.05,.7,'s');
    area(1.6,'g',function(){return [rnd(-W+.3,-W+.48),rnd(-H+.35,H-.35),z+.04];});
    var lx=W-.32;
    rect(lx-.17,lx+.17,-.15,.62,z+.12,1.6,'w');
    area(.6,'d',function(){return [rnd(lx-.15,lx+.15),rnd(-.13,.6),z+.11];});
    for(var r=0;r<4;r++)for(var c=0;c<3;c++){(function(cx,cy){area(.07,'g',function(){var a=Math.random()*6.283,q=Math.random()*.025;return [cx+Math.cos(a)*q,cy+Math.sin(a)*q,z+.13];});})(lx-.09+c*.09,.5-r*.1);}
    ring(lx,-.42,z+.12,.07,.35,'w');line([lx,-.42,z+.16],[lx-.42,-.42,z+.16],.9,'w');line([lx-.42,-.42,z+.16],[lx-.42,-.38,z+.12],.5,'w');
    ring(lx,.72,z+.13,.035,.15,'b');
    return done();};
  COMP.lamp=function(){var top=1.75;
    line([-1.3,top,0],[1.3,top,0],.5,'s');
    [[0,.55,1.25],[.0,.15,.85],[0,-.2,.5]].forEach(function(q){var y=q[1],r=q[2];
      [[-1,0],[.5,.87],[.5,-.87]].forEach(function(d){line([d[0]*r,top,d[1]*r],[d[0]*r,y,d[1]*r],.15,'s');});
      P.push({w:r*3.2,c:'g',f:function(){var a=Math.random()*6.283;return [Math.cos(a)*r,y+R()*.015,Math.sin(a)*r];}});
      P.push({w:r*1.2,c:'w',f:function(){var a=Math.random()*6.283;return [Math.cos(a)*(r+.03),y+.03,Math.sin(a)*(r+.03)];}});});
    area(2.6,'g',function(){var h=Math.random(),a=Math.random()*6.283,rr=(.2+h*1.2)*Math.sqrt(Math.random());return [Math.cos(a)*rr,-.25-h*1.25,Math.sin(a)*rr];});
    var ty=-1.5;rect(-1.5,1.5,ty,ty,0,0,'w');
    box(-1.5,1.5,ty-.06,ty,-.7,.7,1,'w');[[-1.35,-.55],[1.35,-.55],[-1.35,.55],[1.35,.55]].forEach(function(l){line([l[0],ty-.06,l[1]],[l[0],-2.3,l[1]],.6,'w');});
    area(1.4,'g',function(){var a=Math.random()*6.283,rr=1.2*Math.sqrt(Math.random());return [Math.cos(a)*rr,ty+.01,Math.sin(a)*rr*.55];});
    return done();};
  COMP.heat=function(){var W=1.7,y0=-.55,y1=.75,z=0;
    rect(-W,W,y0,y1,z,1,'w');
    for(var x=-W+.12;x<W;x+=.17){line([x,y0+.05,z+.04],[x,y1-.05,z+.04],.55,'c');}
    line([-W,y1+.05,z],[W,y1+.05,z],.6,'s');line([-W,y0-.05,z],[W,y0-.05,z],.6,'s');
    [-W+.25,W-.25].forEach(function(x){line([x,y0-.05,z],[x,-1.05,z],.6,'w');});
    ring(W+.18,y1-.1,z,.12,.5,'w');line([W,y1-.1,z],[W+.06,y1-.1,z],.4,'w');
    area(.25,'o',function(){var a=Math.random()*6.283;return [W+.18+Math.cos(a)*.05,y1-.1+Math.sin(a)*.05,z+.02];});
    /* podno grijanje: zmija cijevi */
    var fy=-1.15;for(var k=0;k<7;k++){var zz=-1.1+k*.36;line([-2.2,fy,zz],[2.2,fy,zz],.9,'o');
      if(k<6){var xe=k%2?-2.2:2.2;P.push({w:.35,c:'o',f:(function(zz,xe){return function(){var a=Math.random()*Math.PI-Math.PI/2;return [xe+(xe>0?1:-1)*Math.cos(a)*.18,fy,zz+.18+Math.sin(a)*.18];};})(zz,xe)});}}
    rect(-2.5,2.5,fy-.02,fy-.02,0,0,'s');line([-2.5,fy-.02,-1.35],[2.5,fy-.02,-1.35],.5,'s');line([-2.5,fy-.02,1.35],[2.5,fy-.02,1.35],.5,'s');
    /* topli zrak koji se diže */
    for(var j=0;j<5;j++){(function(j){var bx=-1.3+j*.65;area(1.1,j%2?'o':'h',function(){var h=Math.random(),y=y1+.15+h*1.5;return [bx+Math.sin(h*7+j)*.18,y,Math.cos(h*5+j)*.12];});})(j);}
    return done();};
  COMP.cam=function(){
    /* nadzorna kamera na zidnom nosaču */
    box(-2.42,-2.3,.25,1.15,-.32,.32,1.6,'s');area(.25,'d',function(){return [-2.3,rnd(.25,1.15),rnd(-.32,.32)];});
    line([-2.3,.72,0],[-1.75,.9,0],5,'w');line([-2.3,.6,0],[-1.75,.82,0],3,'s');
    var A=[-1.95,1.12],B=[.05,.68],dx=B[0]-A[0],dy=B[1]-A[1],Ln=Math.sqrt(dx*dx+dy*dy),ux=dx/Ln,uy=dy/Ln,nx=-uy,ny=ux,r=.33;
    function cyl(t,a,rr){return [A[0]+dx*t+nx*Math.cos(a)*rr,A[1]+dy*t+ny*Math.cos(a)*rr,Math.sin(a)*rr];}
    area(3.2,'w',function(){return cyl(Math.random(),Math.random()*6.283,r);});
    area(1.4,'c',function(){return cyl(rnd(-.08,1.12),rnd(-1.25,1.25),r+.09);});
    function disc(t,r0,r1,w,c){area(w,c,function(){var a=Math.random()*6.283,rr=rnd(r0,r1);return cyl(t,a,rr);});}
    disc(1,.27,.33,1.2,'w');disc(1.01,.2,.24,1,'b');disc(1.01,0,.13,.8,'d');disc(1.015,.05,.08,.6,'b');
    for(var k=0;k<8;k++){(function(k){var a=k/8*6.283;area(.08,'r',function(){return cyl(1.01,a+R()*.08,.17+R()*.01);});})(k);}
    disc(0,0,.33,.5,'s');
    /* vidno polje */
    area(1.1,'b',function(){var t=Math.pow(Math.random(),.7),L2=1.5*t,sp=.55*t;return [B[0]+ux*L2+nx*R()*sp,B[1]+uy*L2+ny*R()*sp*.6,R()*sp];});
    /* portafon */
    var x0=1.3,x1=2.15,y0=-1.45,y1=1.25;
    box(x0,x1,y0,y1,0,.12,2.2,'w');area(.6,'d',function(){return [rnd(x0,x1),rnd(y0,y1),.12];});
    rect(x0+.13,x1-.13,.3,.95,.13,3,'c');area(1.3,'b',function(){return [rnd(x0+.15,x1-.15),rnd(.32,.93),.13];});
    area(.35,'g',function(){var a=Math.random()*6.283,rr=.09*Math.sqrt(Math.random());return [(x0+x1)/2+Math.cos(a)*rr*1.2,.62+.06+Math.sin(a)*rr,.135];});
    ring((x0+x1)/2,1.08,.13,.07,.3,'b');ring((x0+x1)/2,1.08,.13,.03,.15,'w');
    for(var gy=0;gy<5;gy++)line([x0+.25,-.05+gy*.07,.13],[x1-.25,-.05+gy*.07,.13],1.2,'s');
    ring((x0+x1)/2,-.6,.13,.2,.7,'g');ring((x0+x1)/2,-.6,.13,.13,.4,'g');area(.3,'g',function(){var a=Math.random()*6.283,rr=.1*Math.sqrt(Math.random());return [(x0+x1)/2+Math.cos(a)*rr,-.6+Math.sin(a)*rr,.14];});
    rect(x0+.15,x1-.15,-1.25,-1.02,.13,2,'s');
    /* zvučni valovi poziva */
    [.32,.45,.58].forEach(function(rr,i){area(.25,'g',function(){var a=rnd(-.7,.7);return [(x0+x1)/2+Math.cos(a)*rr*1.0+.05,-.6+Math.sin(a)*rr,.14];});});
    return done();};
  COMP.zgrada=function(){
    /* moderna stambena zgrada: dva volumena, staklene fasade, balkoni s ogradama, lamele, penthouse s terasom */
    var y0=-1.55,fh=.34;
    function outl(x0,x1,ya,yb,z0,z1,d,c){line([x0,ya,z1],[x1,ya,z1],d,c);line([x0,yb,z1],[x1,yb,z1],d,c);line([x0,yb,z0],[x1,yb,z0],d*.6,c);line([x0,ya,z1],[x0,yb,z1],d,c);line([x1,ya,z1],[x1,yb,z1],d,c);line([x0,ya,z0],[x0,yb,z0],d,c);line([x0,ya,z0],[x0,ya,z1],d*.6,c);line([x0,yb,z0],[x0,yb,z1],d*.6,c);line([x1,yb,z0],[x1,yb,z1],d*.6,c);}
    function side(x,z0,z1,ya,yb,d,c){line([x,ya,z0],[x,ya,z1],d,c);line([x,yb,z0],[x,yb,z1],d,c);line([x,ya,z0],[x,yb,z0],d,c);line([x,ya,z1],[x,yb,z1],d,c);}
    /* volumen A: 6 katova */
    var ax0=-1.55,ax1=.05,az0=-.7,az1=.6,AF=8,aTop=y0+AF*fh;
    outl(ax0,ax1,y0,aTop,az0,az1,1.5,'w');
    for(var f=0;f<AF;f++){var yy=y0+f*fh;
      /* ploča i balkon koji prelazi preko ruba */
      if(f>0){line([ax0-.12,yy,az1+.32],[ax1+.05,yy,az1+.32],2,'w');line([ax0-.12,yy-.03,az1+.32],[ax1+.05,yy-.03,az1+.32],1,'w');line([ax0-.12,yy,az1],[ax0-.12,yy,az1+.32],.6,'w');line([ax1+.05,yy,az1],[ax1+.05,yy,az1+.32],.4,'w');
        area(.9,'c',function(){var q=yy;return function(){return [rnd(ax0-.12,ax1+.05),q+rnd(.02,.17),az1+.32];};}());
        line([ax0-.12,yy+.18,az1+.32],[ax1+.05,yy+.18,az1+.32],.6,'s');}
      /* staklo od poda do stropa, stanovi */
      for(var c=0;c<4;c++){(function(f,c){var x0=ax0+.07+c*.385,x1=x0+.33,ya=yy+.05,yb=yy+fh-.04,lit=((f*5+c*3)%7)<3;
        rect(x0,x1,ya,yb,az1,.8,lit?'g':'s');line([(x0+x1)/2,ya,az1],[(x0+x1)/2,yb,az1],.4,lit?'g':'s');
        if(lit)area(.32,'g',function(){return [rnd(x0,x1),rnd(ya,yb),az1];});})(f,c);}
      /* bočna fasada s uskim prozorima */
      for(var k=0;k<3;k++){(function(f,k){var z0=az0+.12+k*.48,lit=((f+k*2)%5)===0;side(ax0,z0,z0+.18,yy+.06,yy+fh-.05,.7,lit?'g':'s');})(f,k);}}
    /* penthouse uvučen, krovna terasa s pergolom */
    var px0=ax0+.25,px1=ax1-.35,pz0=az0+.1,pz1=az1-.3,pTop=aTop+.42;
    box(px0,px1,aTop,pTop,pz0,pz1,1,'w');rect(px0+.05,px1-.05,aTop+.04,pTop-.04,pz1,1,'g');area(.5,'g',function(){return [rnd(px0+.05,px1-.05),rnd(aTop+.04,pTop-.04),pz1];});
    line([ax0,aTop+.12,az1],[ax1,aTop+.12,az1],.8,'c');line([ax0,aTop+.12,az0],[ax0,aTop+.12,az1],.5,'c');
    for(var pg=0;pg<7;pg++){var px=px1+.05+pg*.06;}
    line([px0-.05,pTop+.04,pz0-.05],[px1+.05,pTop+.04,pz0-.05],1,'g');line([px0-.05,pTop+.04,pz1+.05],[px1+.05,pTop+.04,pz1+.05],1,'g');
    line([ax0,aTop,az1],[ax1,aTop,az1],1.2,'g');line([ax0,aTop,az0],[ax0,aTop,az1],.8,'g');
    /* volumen B: 4 kata, istaknut naprijed, vertikalne lamele */
    var bx0=.05,bx1=1.75,bz0=-.5,bz1=.95,BF=4,bTop=y0+BF*fh;
    outl(bx0,bx1,y0,bTop,bz0,bz1,1.5,'w');
    for(var f3=1;f3<BF;f3++)line([bx0,y0+f3*fh,bz1],[bx1,y0+f3*fh,bz1],1,'s');
    for(var lx=bx0+.1;lx<bx1-.05;lx+=.11)line([lx,y0+fh,bz1+.06],[lx,bTop+.06,bz1+.06],.7,'w');
    for(var f4=1;f4<BF;f4++){for(var c2=0;c2<3;c2++){(function(f4,c2){var x0=bx0+.1+c2*.55,x1=x0+.45,ya=y0+f4*fh+.05,yb=ya+fh-.09,lit=((f4*3+c2)%4)===1;
      if(lit)area(.45,'g',function(){return [rnd(x0,x1),rnd(ya,yb),bz1+.01];});})(f4,c2);}}
    for(var k2=0;k2<3;k2++){(function(k2){for(var f5=0;f5<BF;f5++){var z0=bz0+.12+k2*.47,lit=((f5*2+k2)%5)===2;side(bx1,z0,z0+.3,y0+f5*fh+.06,y0+(f5+1)*fh-.05,.7,lit?'g':'s');}})(k2);}
    /* krovni vrt na B */
    line([bx0,bTop,bz1],[bx1,bTop,bz1],1.2,'g');line([bx1,bTop,bz0],[bx1,bTop,bz1],.8,'g');
    line([bx0+.05,bTop+.14,bz1-.02],[bx1-.05,bTop+.14,bz1-.02],.7,'c');
    area(.9,'t',function(){var a=Math.random()*6.283,rr=.22*Math.sqrt(Math.random());return [1.3+Math.cos(a)*rr,bTop+.18+Math.random()*.25,.35+Math.sin(a)*rr];});
    for(var pp=0;pp<6;pp++)line([bx0+.15+pp*.12,bTop+.42,bz0+.15],[bx0+.15+pp*.12,bTop+.42,bz1-.25],.35,'w');
    [[bx0+.15,bz0+.15],[bx0+.75,bz0+.15],[bx0+.15,bz1-.25],[bx0+.75,bz1-.25]].forEach(function(q){line([q[0],bTop,q[1]],[q[0],bTop+.42,q[1]],.3,'w');});
    /* prizemlje: stakleni ulaz s nadstrešnicom */
    rect(-.75,.05,y0,y0+.34,az1+.01,1.3,'b');area(.6,'b',function(){return [rnd(-.75,.05),rnd(y0,y0+.34),az1+.01];});
    line([-.9,y0+.38,az1+.45],[.2,y0+.38,az1+.45],1,'w');line([-.9,y0+.38,az1],[-.9,y0+.38,az1+.45],.4,'w');line([.2,y0+.38,az1],[.2,y0+.38,az1+.45],.4,'w');
    /* drveće i tlo */
    [[-2.2,1.4],[2.35,1.6],[-.4,1.9],[1.1,2.0]].forEach(function(t){line([t[0],y0,t[1]],[t[0],y0+.35,t[1]],.3,'s');area(1.3,'t',function(){var a=Math.random()*6.283,u=Math.random()*2-1,rr=.32*Math.cbrt(Math.random()),s2=Math.sqrt(1-u*u);return [t[0]+Math.cos(a)*s2*rr,y0+.6+u*rr*1.1,t[1]+Math.sin(a)*s2*rr];});});
    line([-2.7,y0,1.25],[2.7,y0,1.25],.8,'s');area(.9,'n',function(){return [rnd(-2.8,2.8),y0,rnd(-1.2,2.4)];});
    return done();};
  COMP.tablet=function(){var w=.5,h=.325,r=.035;
    function rr(x0,x1,y0,y1,d,c){var k=Math.min(r,(x1-x0)/4,(y1-y0)/4);line([x0+k,y0,0],[x1-k,y0,0],d,c);line([x0+k,y1,0],[x1-k,y1,0],d,c);line([x0,y0+k,0],[x0,y1-k,0],d,c);line([x1,y0+k,0],[x1,y1-k,0],d,c);
      [[x0+k,y0+k,Math.PI],[x1-k,y0+k,1.5*Math.PI],[x1-k,y1-k,0],[x0+k,y1-k,.5*Math.PI]].forEach(function(q){P.push({w:k*1.6*d,c:c,f:function(){var a=q[2]+Math.random()*Math.PI/2;return [q[0]+Math.cos(a)*k,q[1]+Math.sin(a)*k,0];}});});}
    rr(-w,w,-h,h,9,'w');rr(-w+.018,w-.018,-h+.018,h-.018,4,'s');
    var X0=-w+.035,X1=w-.035,Yt=h-.075,Yb=-h+.035,g=.012;
    for(var i=0;i<7;i++){var cw=(X1-X0)/7;rr(X0+i*cw+.008,X0+(i+1)*cw-.008,Yt-.005,Yt+.03,1.6,'p');}
    var cols=[1.15,1,1,1],tot=4.15,xs=[X0];cols.forEach(function(c){xs.push(xs[xs.length-1]+(X1-X0)*c/tot);});
    var y0=Yt-.03,yr=[y0,y0-(y0-Yb-.09)/2,Yb+.09,Yb];
    rr(xs[0]+g/2,xs[1]-g/2,yr[2]+g/2,yr[0]-g/2,3,'p');
    rr(xs[1]+g/2,xs[3]-g/2,yr[1]+g/2,yr[0]-g/2,3,'p');rr(xs[3]+g/2,xs[4]-g/2,yr[1]+g/2,yr[0]-g/2,3,'p');
    for(var j=1;j<4;j++)rr(xs[j]+g/2,xs[j+1]-g/2,yr[2]+g/2,yr[1]-g/2,3,'p');
    rr(xs[0]+g/2,xs[4]-g/2,yr[3]+g/2,yr[2]-g/2,3,'p');
    area(2.5,'d',function(){return [rnd(-w+.02,w-.02),rnd(-h+.02,h-.02),0];});
    area(.6,'g',function(){return [rnd(xs[0]+.02,xs[1]-.04),rnd(yr[1]+.03,yr[0]-.03),0];});
    return done();};
  var CC={};function compInit(name){var D=COMP[name](),pos=new Float32Array(N*3),col=new Float32Array(N*3),j=0,sc=name==='villa'?.82:name==='tablet'?1:name==='cam'?.66:name==='zgrada'?.85:.95,dy=name==='villa'?.2:0;
    for(var i=0;i<N;i++){var u=(i+.5)/N;while(D[j].e<u&&j<D.length-1)j++;var p=D[j].f(),c=VC[D[j].c];pos.set([p[0]*sc,p[1]*sc+dy,p[2]*sc],i*3);col.set([c.r,c.g,c.b],i*3);}
    CC[name]={p:pos,c:col};return CC[name];}
  var VC={w:new THREE.Color('#e3ebf7'),g:new THREE.Color('#f3c66b'),b:new THREE.Color('#3f9bff'),n:new THREE.Color('#4f7a63'),t:new THREE.Color('#8fc6a0'),s:new THREE.Color('#8f9fb6'),c:new THREE.Color('#d6dde8'),r:new THREE.Color('#ff4b4b'),d:new THREE.Color('#2c3a52'),o:new THREE.Color('#ff8a3d'),p:new THREE.Color('#a99bff'),h:new THREE.Color('#ff4f2e')};
  var shapes={
    sphere:function(i){var y=1-2*(i+.5)/N,rr=Math.sqrt(1-y*y),a=i*2.39996;return [Math.cos(a)*rr*2.7,y*2.7,Math.sin(a)*rr*2.7];},
    dust:function(){return [R()*9,R()*5,R()*4-1];},
    house:function(i){return edges(HOUSE,i).map(function(v){return v*1.15});},
    bulb:function(i){if(i%4){var y=1-2*Math.random(),rr=Math.sqrt(1-y*y),a=Math.random()*6.283;return [Math.cos(a)*rr*1.2,y*1.2+.5,Math.sin(a)*rr*1.2];}
      var a2=Math.random()*6.283,h=Math.random();return [Math.cos(a2)*.5,-.9-h*.9,Math.sin(a2)*.5];},
    wave:function(i){var x=R()*3,z=R()*2;return [x,Math.sin(x*2.2)*.45*Math.cos(z*1.5),z];},
    curtain:function(i){var c=i%14,x=-1.8+c*.28,y=R()*1.7;return [x+Math.sin(y*3+c)*.06,y,Math.sin(c*1.3)*.25];},
    shield:function(i){var k=i%3,sd=i%2?1:-1,u=Math.random(),x,y;
      if(k===0){x=R()*1.2;y=1.2;}else if(u<.4){x=sd*1.2;y=1.2-u/.4;}else{var v=(u-.4)/.6;x=sd*1.2*(1-v*v);y=.2-1.8*v;}
      return [x+R()*.025,y+R()*.025,R()*.06];},
    eye:function(i){var a=Math.random()*6.283;if(i%3===0){var rr=.45*Math.sqrt(Math.random());return [Math.cos(a)*rr,Math.sin(a)*rr,0];}
      var k=i%2?1:-1;return [Math.cos(a)*1.9, k*Math.abs(Math.sin(a))*.9,0];}
  };
  var g=new THREE.BufferGeometry(),pos=new Float32Array(N*3),col=new Float32Array(N*3),tgt=new Float32Array(N*3),c1=new THREE.Color('#f3c66b'),c2=new THREE.Color('#9fb3d1');
  var base=new Float32Array(N*3),ctg=new Float32Array(N*3);for(var i=0;i<N;i++){var d=shapes.dust(i);pos.set(d,i*3);var c=Math.random()<.2?c1:c2;base.set([c.r,c.g,c.b],i*3);}col.set(base);ctg.set(base);
  g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('color',new THREE.BufferAttribute(col,3));
  var m=new THREE.PointsMaterial({size:mob?.03:.022,vertexColors:true,transparent:true,opacity:.9,blending:THREE.AdditiveBlending,depthWrite:false});
  var pts=new THREE.Points(g,m);sc.add(pts);
  var offX=0,goalX=0,cur='',opT=0;
  function tabDust(){var D=window.fielTabletDust&&window.fielTabletDust(N);if(!D)return CC.tablet||compInit('tablet');var c=new Float32Array(N*3);for(var i=0;i<N;i++){var k=VC[D.k[i]]||VC.w;c[i*3]=k.r;c[i*3+1]=k.g;c[i*3+2]=k.b;}CC.tablet={p:D.p,c:c};return CC.tablet;}window.fielTabDust=function(){if(cur==='tablet'){var C=tabDust();ctg.set(C.c);}};
  function shape(name,x){if(name===cur&&x===goalX)return;cur=name;goalX=x;opT=name==='dust'?.43:.9;if(COMP[name]){var C=name==='tablet'?tabDust():(CC[name]||compInit(name));if(name!=='tablet'){tgt.set(C.p);measure();}ctg.set(C.c);return;}var f=shapes[name];for(var i=0;i<N;i++)tgt.set(f(i),i*3);ctg.set(base);}
  var shW=4,shH=3,slot=null,sx=0,sy=0,ss=1;function measure(){var a=1e9,b=-1e9,c=1e9,d=-1e9;for(var i=0;i<N;i+=7){var X=tgt[i*3],Z=tgt[i*3+2],Y=tgt[i*3+1],R=Math.sqrt(X*X+Z*Z);if(-R<a)a=-R;if(R>b)b=R;if(Y<c)c=Y;if(Y>d)d=Y;}shW=b-a;shH=d-c;}
  window.fielShape=shape;
  var secs=[].slice.call(document.querySelectorAll('[data-shape]'));
  function pick(){var best=null,bv=0;secs.forEach(function(s){var b=s.getBoundingClientRect(),v=Math.min(b.bottom,innerHeight)-Math.max(b.top,0);if(v>bv){bv=v;best=s;}});
    if(best){slot=mob?best.querySelector('.mslot'):null;}if(best&&!best.dataset.locked){var x=mob?0:parseFloat(best.dataset.x||0);shape(mob&&!slot&&best.dataset.mshape||best.dataset.shape,x);}}
  addEventListener('scroll',pick,{passive:true});pick();
  var mx=0,my=0;addEventListener('pointermove',function(e){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5;});
  var t=0,ry=0,rx=0;(function f(){t+=.003;var TBm0=cur==='tablet';var p=g.attributes.position.array;
    if(cur==='tablet'&&CC.tablet){var te=document.getElementById('tabwrap');if(te){var tr=te.getBoundingClientRect(),hh=Math.tan(25*Math.PI/180)*7,hw=hh*cam.aspect,tcx=((tr.left+tr.width/2)/innerWidth*2-1)*hw,tcy=-((tr.top+tr.height/2)/innerHeight*2-1)*hh,tsw=tr.width/innerWidth*2*hw,TBp=CC.tablet.p;for(var q=0;q<N;q++){tgt[q*3]=TBp[q*3]*tsw+tcx;tgt[q*3+1]=TBp[q*3+1]*tsw+tcy;tgt[q*3+2]=0;}}}
    m.opacity+=(opT-m.opacity)*.06;var szT=cur==='dust'?(mob?.026:.02):(mob?.03:.022);m.size+=(szT-m.size)*.06;var cc=g.attributes.color.array;for(var i=0;i<N*3;i++){p[i]+=(tgt[i]-p[i])*.045;cc[i]+=(ctg[i]-cc[i])*.05;}
    g.attributes.position.needsUpdate=true;g.attributes.color.needsUpdate=true;offX+=(goalX-offX)*.05;
    var gx=offX,gy=0,gs=1;if(slot&&!TBm0&&COMP[cur]){var sr=slot.getBoundingClientRect(),h2=Math.tan(25*Math.PI/180)*7,w2=h2*cam.aspect;gx=((sr.left+sr.width/2)/innerWidth*2-1)*w2;gy=-((sr.top+sr.height/2)/innerHeight*2-1)*h2;gs=Math.min(sr.width/innerWidth*2*w2*.92/shW,sr.height/innerHeight*2*h2*.9/shH);}sx+=(gx-sx)*.12;sy+=(gy-sy)*.12;ss+=(gs-ss)*.08;pts.position.x=sx;pts.position.y=sy;pts.scale.setScalar(ss);var V=!!COMP[cur],TBm=cur==='tablet';if(TBm){ry+=(0-ry)*.08;rx+=(0-rx)*.08;}else{ry+=((V?(cur==='villa'?-.55:-.35)+Math.sin(t*2)*.4:t*1.2)+mx*.5-ry)*.04;rx+=((cur==='villa'?.42:cur==='lamp'?.32:cur==='heat'?.28:V?.08:0)+my*.3+Math.sin(t)*.08-rx)*.04;}pts.rotation.y=ry;pts.rotation.x=rx;
    r.render(sc,cam);requestAnimationFrame(f);})();
})();
(function(){
  var app=document.getElementById('app');if(app&&matchMedia('(pointer:fine)').matches){var w=app.parentElement;w.style.perspective='1200px';
    addEventListener('pointermove',function(e){var x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;app.style.transform='rotateY('+(x*10)+'deg) rotateX('+(-y*8)+'deg)';});}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.15});
  [].forEach.call(document.querySelectorAll('.up'),function(el,i){el.style.transitionDelay=(i%4*80)+'ms';io.observe(el);});
  var sol=document.querySelector('.sol');if(sol){var cards=[].slice.call(sol.querySelectorAll('[data-s]'));
    function act(c){cards.forEach(function(k){k.classList.toggle('act',k===c)});sol.dataset.shape=c.dataset.s;sol.dataset.locked='';if(window.fielShape)window.fielShape(c.dataset.s,innerWidth<700?0:-2.6);}
    cards.forEach(function(c){c.addEventListener('mouseenter',function(){act(c)});c.addEventListener('click',function(){act(c)});c.addEventListener('focus',function(){act(c)});});}

  var sl=document.querySelector('.sol-list'),sd=document.querySelector('.sol-dots');if(sl&&sd){var cs=[].slice.call(sl.querySelectorAll('[data-s]'));sd.innerHTML=cs.map(function(){return '<i></i>'}).join('');var dts=[].slice.call(sd.children);
    function cur(){var i=Math.round(sl.scrollLeft/((cs[0].offsetWidth||1)+10));i=Math.max(0,Math.min(cs.length-1,i));dts.forEach(function(d,k){d.classList.toggle('on',k===i)});return i;}
    sl.addEventListener('scroll',cur,{passive:true});cur();
    [].forEach.call(document.querySelectorAll('[data-sol]'),function(b){b.addEventListener('click',function(){var i=Math.max(0,Math.min(cs.length-1,cur()+(+b.dataset.sol)));sl.scrollTo({left:i*(cs[0].offsetWidth+10),behavior:'smooth'});});});}
  var top=document.querySelector('.top');addEventListener('scroll',function(){top.classList.toggle('scrolled',scrollY>40)},{passive:true});
  var clk=document.getElementById('sat');if(clk){(function u(){clk.textContent=new Date().toLocaleTimeString('hr-HR');setTimeout(u,1000)})();}
})();
"""

NAV_CSS = '''
/* izbornik: kategorije s padajucim panelom, na mobitelu cijeli ekran s + */
.top nav .nl,.md-b{text-decoration:none;color:var(--text);font:400 .95rem Jost,sans-serif}.top nav .nl[aria-current],.md.cur>.md-b,.md.open>.md-b{color:#f3c66b}
.md-b{background:none;border:0;cursor:pointer;padding:26px 0;display:inline-flex;align-items:center;gap:8px}.md-b i{width:7px;height:7px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:translateY(-2px) rotate(45deg);transition:transform .2s}
.md.open .md-b i{transform:translateY(1px) rotate(-135deg)}
.md-m{position:fixed;left:0;right:0;top:74px;padding:0 max(20px,3vw);opacity:0;visibility:hidden;transform:translateY(6px);transition:opacity .18s,transform .18s,visibility .18s;z-index:40}
.md-in{max-width:1640px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:28px 40px;padding:34px 40px 38px;border-radius:0 0 22px 22px;background:linear-gradient(180deg,#0d1a2c,#0a1422);border:1px solid var(--line2);border-top:0;box-shadow:0 30px 70px rgba(0,0,0,.6)}
@media (hover:hover) and (min-width:1181px){.md:hover .md-m{opacity:1;visibility:visible;transform:none}.md:hover>.md-b{color:#f3c66b}}
.md.open .md-m{opacity:1;visibility:visible;transform:none}
.mg{display:grid;align-content:start;gap:2px}.mg b{font:500 .74rem "IBM Plex Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:0 0 8px 12px}
.top .mg a{display:flex;align-items:center;gap:14px;padding:11px 12px;border-radius:12px;color:var(--text);text-decoration:none;font:400 1.02rem Jost,sans-serif;white-space:normal}.top .mg a:hover{background:rgba(217,173,82,.1);color:#f3c66b}
.mg svg{flex:none;width:22px;height:22px;fill:none;stroke:#d9ad52;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.top nav .mob,.tel-b{display:none}
@media (max-width:1180px){
 .top .wrap{gap:10px}
 .top nav{display:none;position:fixed;left:0;right:0;top:74px;bottom:0;height:auto;overflow-y:auto;flex-direction:column;align-items:stretch;gap:0;padding:10px max(20px,3vw) 40px;background:var(--bg);border-top:1px solid var(--line);margin:0;white-space:normal;z-index:40}
 .top.menu-open nav{display:flex}
 .top nav .nl,.top nav .md-b{display:flex;width:100%;justify-content:space-between;align-items:center;padding:20px 4px;font:500 1.35rem Jost,sans-serif;border:0;border-bottom:1px solid var(--line)}
 .md-b i{width:14px;height:14px;border:0;transform:none;position:relative}.md-b i::before,.md-b i::after{content:"";position:absolute;left:0;top:6px;width:14px;height:2px;background:currentColor;transition:transform .2s}.md-b i::after{transform:rotate(90deg)}.md.open .md-b i{transform:none}.md.open .md-b i::after{transform:rotate(0)}
 .md-m{position:static;padding:0;opacity:1;visibility:visible;transform:none;display:none}.md.open .md-m{display:block}
 .md-in{grid-template-columns:1fr;gap:18px;padding:16px 0 20px;border:0;border-radius:0;background:none;box-shadow:none;border-bottom:1px solid var(--line)}
 .top nav .mob{display:flex}.top nav .m-tel{align-items:center;gap:14px;padding:26px 4px;font:500 1.35rem Jost,sans-serif;color:var(--text);text-decoration:none;border:0}.m-tel svg{width:24px;height:24px;fill:none;stroke:#d9ad52;stroke-width:1.6;stroke-linejoin:round}
 .tel-b{display:grid;place-items:center;order:1;margin-left:auto;width:42px;height:42px;border-radius:50%;border:1px solid var(--line2);flex:none}.tel-b svg{width:19px;height:19px;fill:none;stroke:var(--text);stroke-width:1.6;stroke-linejoin:round}
 .top .cta{order:2;margin-left:0}.top .menu-b{order:3;margin-left:0}
 html.menu-lock,html.menu-lock body{overflow:hidden}
}
'''
THEME_CSS = '[data-tema=svijetla] .dark{--bg:#f6f4ef;--bg2:#ebe7df;--card:#fff;--text:#2a3442;--muted:#5a6573;--line:rgba(20,35,55,.12);--line2:rgba(20,35,55,.22);--ink:#0f1b2b}[data-tema=svijetla] body{background:#f6f4ef}[data-tema=svijetla] .fx #fx,[data-tema=svijetla] .fx #cestice{filter:invert(1) hue-rotate(180deg);opacity:.9}[data-tema=mjesano] .fx section.lt{--bg:#f6f4ef;--bg2:#ebe7df;--card:#fff;--text:#2a3442;--muted:#5a6573;--line:rgba(20,35,55,.12);--line2:rgba(20,35,55,.22);--ink:#0f1b2b;background:var(--bg);color:var(--text);position:relative;z-index:2}[data-tema=svijetla] .fx .top,[data-tema=svijetla] .fx .top.scrolled{background:#fffdf9;box-shadow:0 8px 26px -16px rgba(15,27,43,.35);border-bottom:1px solid rgba(20,35,55,.08)}[data-tema=svijetla] .fx h1 em{background:linear-gradient(90deg,#a87a22,#d0a046,#8c6418,#a87a22);-webkit-background-clip:text;background-clip:text;color:transparent}[data-tema=mjesano] .fx .lt h1 em{background:linear-gradient(90deg,#a87a22,#d0a046,#8c6418,#a87a22);-webkit-background-clip:text;background-clip:text;color:transparent}[data-tema=svijetla] .fx h2 em,[data-tema=svijetla] .fx .sub h2 em,[data-tema=svijetla] .fx .manifest em{color:#a87a22}[data-tema=mjesano] .fx .lt h2 em,[data-tema=mjesano] .fx .lt h2 em,[data-tema=mjesano] .fx .lt .manifest em{color:#a87a22}[data-tema=svijetla] .fx .card,[data-tema=svijetla] .fx .sol-list [data-s],[data-tema=svijetla] .fx .sub .lined>div,[data-tema=svijetla] .fx .steps li,[data-tema=svijetla] .fx .roles>div,[data-tema=svijetla] .fx .process article,[data-tema=svijetla] .fx .faq details,[data-tema=svijetla] .fx .info>div,[data-tema=svijetla] .fx .form{background:#fff;border-color:rgba(20,35,55,.1);box-shadow:0 20px 44px -30px rgba(15,27,43,.4)}[data-tema=mjesano] .fx .lt .card,[data-tema=mjesano] .fx .lt .sol-list [data-s],[data-tema=mjesano] .fx .lt .lined>div,[data-tema=mjesano] .fx .lt .steps li,[data-tema=mjesano] .fx .lt .roles>div,[data-tema=mjesano] .fx .lt .process article,[data-tema=mjesano] .fx .lt .faq details,[data-tema=mjesano] .fx .lt .info>div,[data-tema=mjesano] .fx .lt .form{background:#fff;border-color:rgba(20,35,55,.1);box-shadow:0 20px 44px -30px rgba(15,27,43,.4)}[data-tema=svijetla] .fx .sol-list [data-s].act,[data-tema=svijetla] .fx .roles>div:first-child{background:linear-gradient(160deg,rgba(217,173,82,.22),#fff);border-color:rgba(181,134,42,.55)}[data-tema=mjesano] .fx .lt .sol-list [data-s].act,[data-tema=mjesano] .fx .lt .roles>div:first-child{background:linear-gradient(160deg,rgba(217,173,82,.22),#fff);border-color:rgba(181,134,42,.55)}[data-tema=svijetla] .fx .warranty{background:linear-gradient(135deg,rgba(217,173,82,.2),#fff);border-color:rgba(181,134,42,.4)}[data-tema=mjesano] .fx .lt .warranty{background:linear-gradient(135deg,rgba(217,173,82,.2),#fff);border-color:rgba(181,134,42,.4)}[data-tema=svijetla] .fx .band,[data-tema=svijetla] .fx .sub .tinted{background:rgba(226,221,211,.55)}[data-tema=mjesano] .fx .lt .band,[data-tema=mjesano] .fx .lt .tinted{background:rgba(226,221,211,.55)}[data-tema=svijetla] .fx .form input,[data-tema=svijetla] .fx .form select,[data-tema=svijetla] .fx .form textarea{background:#f6f4ef;color:#1d2735;border-color:rgba(20,35,55,.16)}[data-tema=mjesano] .fx .lt .form input,[data-tema=mjesano] .fx .lt .form select,[data-tema=mjesano] .fx .lt .form textarea{background:#f6f4ef;color:#1d2735;border-color:rgba(20,35,55,.16)}[data-tema=svijetla] .fx .check{color:#6e500f;background:rgba(243,198,107,.25)}[data-tema=mjesano] .fx .lt .check{color:#6e500f;background:rgba(243,198,107,.25)}[data-tema=svijetla] .fx .glow-beam{background:radial-gradient(closest-side,rgba(217,173,82,.2),transparent)}[data-tema=mjesano] .fx .lt .glow-beam{background:radial-gradient(closest-side,rgba(217,173,82,.2),transparent)}[data-tema=svijetla] .fx .dplan svg{background:#fff}[data-tema=mjesano] .fx .lt .dplan svg{background:#fff}[data-tema=svijetla] .fx .process .n,[data-tema=svijetla] .fx .steps li::before,[data-tema=svijetla] .fx .warranty strong,[data-tema=svijetla] .fx .sub ol.day time,[data-tema=svijetla] .fx .faq summary::after,[data-tema=svijetla] .fx .form .consent a{color:#a87a22}[data-tema=mjesano] .fx .lt .process .n,[data-tema=mjesano] .fx .lt .steps li::before,[data-tema=mjesano] .fx .lt .warranty strong,[data-tema=mjesano] .fx .lt ol.day time,[data-tema=mjesano] .fx .lt .faq summary::after,[data-tema=mjesano] .fx .lt .form .consent a{color:#a87a22}[data-tema=svijetla] .fx .sent{color:#1b8a52}[data-tema=mjesano] .fx .lt .sent{color:#1b8a52}[data-tema=svijetla] .fx .dash figcaption,[data-tema=svijetla] .fx .dphone figcaption,[data-tema=svijetla] .fx .plan figcaption{color:#5d6876}[data-tema=mjesano] .fx .lt .dash figcaption,[data-tema=mjesano] .fx .lt .dphone figcaption,[data-tema=mjesano] .fx .lt .plan figcaption{color:#5d6876}.tema-sw{position:fixed;left:14px;bottom:14px;z-index:70;display:flex;gap:2px;padding:4px;border-radius:99px;background:rgba(8,15,26,.88);border:1px solid rgba(190,205,228,.25);box-shadow:0 10px 30px -10px rgba(0,0,0,.6);font:500 .74rem Jost,sans-serif;backdrop-filter:blur(8px)}.tema-sw span{color:rgba(233,238,245,.6);padding:6px 6px 6px 8px}.tema-sw button{font:inherit;color:#e9eef5;background:none;border:0;padding:6px 10px;border-radius:99px;cursor:pointer}.tema-sw button.on{background:#d9ad52;color:#0b1220}@media (max-width:560px){.tema-sw{left:8px;bottom:8px;font-size:.7rem}.tema-sw span{display:none}}[data-tema=svijetla] .fx .dplan svg text,[data-tema=mjesano] .fx .lt .dplan svg text{fill:#4a5666}[data-tema=svijetla] .fx .dplan svg line,[data-tema=svijetla] .fx .dplan svg path,[data-tema=mjesano] .fx .lt .dplan svg line,[data-tema=mjesano] .fx .lt .dplan svg path{stroke:#7d8a9b}'
THEME_JS = '<script>(function(){var q=(location.search.match(/[?&]tema=(\\w+)/)||[])[1],t;try{t=q||localStorage.getItem(\'fielTema\');}catch(e){t=q;}t=\'mjesano\';document.documentElement.setAttribute(\'data-tema\',t);\nvar DARK=\'.demo-sec,.contact,.upit,.sol,.gal\';\nfunction apply(t){document.documentElement.setAttribute(\'data-tema\',t);try{localStorage.setItem(\'fielTema\',t);}catch(e){}\n [].forEach.call(document.querySelectorAll(\'main section, body > section\'),function(s){s.classList.toggle(\'lt\',t===\'mjesano\'&&!s.matches(DARK));});\n [].forEach.call(document.querySelectorAll(\'img.logo-img\'),function(i){i.src=t===\'svijetla\'?\'fiel-logo-svijetla.svg\':\'fiel-logo.svg\';});\n [].forEach.call(document.querySelectorAll(\'.tema-sw button\'),function(b){b.classList.toggle(\'on\',b.dataset.t===t);});}\nwindow.fielTema=apply;\ndocument.addEventListener(\'DOMContentLoaded\',function(){apply(\'mjesano\');});})();</script>'
FX_CSS = """
#fx{position:fixed;inset:0;width:100vw;height:100vh;z-index:0;pointer-events:none}
.fx main,.fx footer,.fx .top{position:relative;z-index:1}.fx .top{position:sticky;z-index:20}
.fx section,.fx .hero{background:transparent}.fx .band{background:rgba(14,24,40,.55)}
.fx .card{background:rgba(17,29,48,.72);backdrop-filter:blur(6px)}
.app{transition:transform .25s ease-out;transform-style:preserve-3d}
.top.scrolled{background:rgba(8,15,26,.7)}
.up{opacity:0;transform:translateY(28px);transition:opacity .8s,transform .8s}.up.in{opacity:1;transform:none}
.fx h1 em{background:linear-gradient(90deg,#f3c66b,#d9ad52,#fff1cf,#d9ad52);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:sheen 6s linear infinite}
@keyframes sheen{to{background-position:-300% 0}}
.sol .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:48px;align-items:start}
.sol-list{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.sol-list [data-s]{text-decoration:none;cursor:pointer;text-align:left;font:inherit;color:inherit;background:rgba(17,29,48,.6);border:1px solid var(--line);border-radius:18px;padding:22px;display:grid;gap:8px;transition:background .3s,border-color .3s,transform .3s}
.sol-list [data-s].act{background:linear-gradient(160deg,rgba(217,173,82,.22),rgba(17,29,48,.7));border-color:rgba(217,173,82,.6);transform:translateY(-3px)}
.sol-list b{font:500 1.1rem Jost,sans-serif;color:var(--ink)}.sol-more{font-style:normal;font:500 .85rem Jost,sans-serif;color:var(--gold);text-decoration:none;justify-self:start;opacity:0;transition:opacity .3s}.sol-list [data-s].act .sol-more,.sol-list [data-s]:focus-within .sol-more{opacity:1}@media (max-width:700px){.sol-more{opacity:1}}.sol-list span{color:var(--muted);font-size:.95rem}
.clock{font:500 .8rem "IBM Plex Mono",monospace;color:var(--muted);letter-spacing:.08em}
.glow-beam{position:absolute;width:900px;height:900px;left:-300px;top:-400px;background:radial-gradient(closest-side,rgba(66,92,122,.45),transparent);filter:blur(40px);pointer-events:none;z-index:0}
@media (max-width:960px){.sol .wrap{grid-template-columns:1fr}.sol-list{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.up{opacity:1;transform:none}.fx h1 em{animation:none}}
"""

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth;background:#080f1a;min-height:100%}@media (max-width:700px){.fx *:not(.top):not(.top *){-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}
body{margin:0;font:400 18px/1.6 "Source Sans 3",system-ui,sans-serif;background:var(--bg);color:var(--text)}
:root{--gold:#d9ad52;--gold2:#f3c66b}
.dark{--bg:#080f1a;--bg2:#0e1828;--card:#111d30;--text:#e9eef5;--muted:rgba(233,238,245,.78);--line:rgba(190,205,228,.12);--line2:rgba(190,205,228,.22);--ink:#f4f6fa}
.light{--bg:#fbfbfa;--bg2:#eef1f5;--card:#fff;--text:#33404f;--muted:#64717f;--line:#d9dfe7;--line2:#c3ccd8;--ink:#1f3550}
h1,h2,h3{font-family:Jost,system-ui,sans-serif;color:var(--ink);margin:0;font-weight:300;letter-spacing:-.025em;text-wrap:balance}
h1{font-size:clamp(2.4rem,6vw,4.6rem);line-height:1.02}h2{font-size:clamp(1.7rem,3.6vw,2.7rem);line-height:1.1}h3{font-weight:500;font-size:1.12rem;letter-spacing:0}
em{font-style:italic;font-weight:500;color:var(--gold2)} .light em{color:#b5862a}
p{margin:0}a{color:inherit}
.wrap{max-width:1640px;margin:0 auto;padding:0 max(20px,3vw,env(safe-area-inset-left,0px))}
.top{position:sticky;top:0;z-index:20;backdrop-filter:blur(12px);background:color-mix(in srgb,var(--bg) 75%,transparent);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:28px;height:74px}.top .logo{height:42px;width:auto}
.top nav{display:flex;gap:clamp(12px,1.4vw,24px);margin-left:auto;font:400 .93rem Jost,sans-serif;align-items:center;white-space:nowrap}.top nav a[aria-current]{color:#f3c66b}.top nav a{text-decoration:none;color:var(--muted)}
.dd{position:relative}.dd-b{background:none;border:0;color:var(--muted);font:inherit;cursor:pointer;padding:0;display:inline-flex;align-items:center;gap:6px}.dd-b i{font-style:normal;font-size:.75em;transition:transform .2s}.dd.open .dd-b i{transform:rotate(180deg)}.dd.cur .dd-b,.top nav a[aria-current]{color:#f3c66b}
.dd-m{position:absolute;top:calc(100% + 18px);left:50%;transform:translate(-50%,6px);min-width:340px;display:grid;gap:4px;padding:10px;border-radius:18px;background:linear-gradient(180deg,color-mix(in srgb,var(--bg) 88%,#fff 12%),var(--bg));border:1px solid var(--line2);box-shadow:0 24px 60px rgba(0,0,0,.55);z-index:30;opacity:0;visibility:hidden;transition:opacity .2s,transform .2s,visibility .2s}
.dd-m::before{content:"";position:absolute;left:0;right:0;top:-18px;height:18px}
.dd:hover .dd-m,.dd.open .dd-m,.dd:focus-within .dd-m{opacity:1;visibility:visible;transform:translate(-50%,0)}
.top .dd-m a{display:grid;gap:2px;padding:12px 14px;border-radius:12px;color:var(--text)}.top .dd-m a:hover,.top .dd-m a[aria-current]{background:rgba(217,173,82,.12)}.dd-m b{font:500 1rem Jost,sans-serif}.dd-m span{font-size:.88rem;color:var(--muted);line-height:1.35}.top .dd-m a[aria-current] b{color:#f3c66b}
.menu-b{display:none;margin-left:auto;width:42px;height:42px;border-radius:50%;border:1px solid var(--line2);background:none;cursor:pointer;flex-direction:column;align-items:center;justify-content:center;gap:5px}.menu-b i{display:block;width:18px;height:1.5px;background:var(--text);transition:transform .2s,opacity .2s}
.top.menu-open .menu-b i:nth-child(1){transform:translateY(6.5px) rotate(45deg)}.top.menu-open .menu-b i:nth-child(2){opacity:0}.top.menu-open .menu-b i:nth-child(3){transform:translateY(-6.5px) rotate(-45deg)}
.cta{display:inline-flex;align-items:center;gap:10px;font:500 .95rem Jost,sans-serif;padding:11px 14px 11px 20px;border-radius:999px;border:1px solid var(--line2);text-decoration:none;color:var(--ink)}
.cta i{width:26px;height:26px;border-radius:50%;background:var(--gold);display:grid;place-items:center;font-style:normal;color:#0b1220}
.btn{display:inline-flex;align-items:center;justify-content:center;font:500 1rem Jost,sans-serif;padding:15px 26px;border-radius:999px;text-decoration:none;border:1px solid var(--line2);color:var(--ink)}
.btn.gold{background:var(--gold);border-color:var(--gold);color:#0b1220;box-shadow:0 12px 40px -14px rgba(217,173,82,.75)}
.hero{position:relative;padding:72px 0 88px;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1fr 1.05fr;gap:56px;align-items:center;position:relative;z-index:2}
.hero p.lead{color:var(--text);font-size:1.15rem;max-width:32em;margin-top:22px}
.hero .row{display:flex;gap:12px;flex-wrap:wrap;margin-top:30px}
.facts{display:grid;grid-template-columns:repeat(3,auto);gap:28px;margin-top:44px;justify-content:start}
.facts b{display:block;font:400 1.35rem Jost,sans-serif;color:var(--ink)}.facts small{display:block;line-height:1.3;margin-top:4px;color:var(--muted);font-size:.85rem}
.ghost{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font:500 clamp(9rem,28vw,24rem) Jost,sans-serif;letter-spacing:.06em;color:var(--ink);opacity:.035;pointer-events:none;white-space:nowrap;z-index:1}
#cestice{position:absolute;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}
.label{font:500 .74rem "IBM Plex Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
/* aplikacija */
.app{background:linear-gradient(180deg,#0f1a2c,#0b1422);border:1px solid rgba(190,205,228,.16);border-radius:26px;padding:18px;color:#e9eef5;box-shadow:0 40px 90px -40px rgba(0,0,0,.8),0 0 0 8px rgba(255,255,255,.02);display:grid;gap:14px}
.app-top{display:flex;justify-content:space-between;align-items:center}.app-top b{font:500 1.1rem Jost,sans-serif;display:block}.app-top small{color:rgba(233,238,245,.55);font-size:.8rem}
.pill{font:400 .85rem Jost,sans-serif;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.06)}
.plan-svg{display:block;width:100%;height:auto}
.room{cursor:pointer;outline:none}.room .floor{fill:#0d1726;transition:fill .5s}.room:hover .floor,.room:focus-visible .floor{fill:#13213a}
.room .glow{opacity:0;transition:opacity .6s}.room.on .glow{opacity:1}.app.dim .room.on .glow{opacity:.45}
.room text{font:500 10px "IBM Plex Mono",monospace;letter-spacing:.08em;fill:rgba(233,238,245,.45)}.room.on text{fill:#fff7e6}
.room .bulb{fill:#2a3a55;transition:fill .4s}.room.on .bulb{fill:#f3c66b}
.furn rect{fill:none;stroke:rgba(190,205,228,.18);stroke-width:1.5}
.walls path{fill:none;stroke:#8fa1ba;stroke-width:4;stroke-linecap:square}.door-out{stroke:#d9ad52;stroke-width:4}
.scenes{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}
.scenes button{font:500 .82rem Jost,sans-serif;color:#e9eef5;background:rgba(255,255,255,.05);border:1px solid rgba(190,205,228,.12);border-radius:12px;padding:10px 4px;cursor:pointer}
.scenes button.on{background:var(--gold);color:#0b1220;border-color:var(--gold)}
.chips{display:flex;gap:14px;flex-wrap:wrap;font-size:.82rem;color:rgba(233,238,245,.7)}.chips i{display:inline-block;width:8px;height:8px;border-radius:50%;background:#5c6b80;margin-right:7px}
.chips i.ok,.chips .armed i{background:#4fbf7f}.hint{font:400 .75rem "IBM Plex Mono",monospace;color:rgba(233,238,245,.4);text-align:center}
/* sekcije */
section{padding:96px 0;position:relative}
.manifest{font:300 clamp(1.7rem,4vw,3rem)/1.25 Jost,sans-serif;max-width:22em;color:var(--ink);letter-spacing:-.02em}
.reveal span{opacity:.18;transition:opacity .35s}.reveal span.lit{opacity:1}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:44px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px;display:grid;gap:10px;align-content:start}
.card p{color:var(--muted);font-size:1rem}.card .n{font:300 2.4rem Jost,sans-serif;color:var(--gold)}
.icon{width:38px;height:38px;border-radius:12px;border:1px solid var(--line2);display:grid;place-items:center;color:var(--gold)}
.band{background:var(--bg2);border-block:1px solid var(--line)}
.contact .wrap{display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:end}
.phone{font:300 clamp(2rem,5vw,3.4rem) Jost,sans-serif;color:var(--ink);text-decoration:none;display:block;margin-top:18px}
footer{padding:56px 0 30px;border-top:1px solid var(--line);color:var(--muted);font-size:.9rem;position:relative;overflow:hidden}
footer .big{font:500 clamp(3.5rem,12vw,8rem)/0.8 Jost,sans-serif;letter-spacing:.05em;color:var(--ink);opacity:.05;margin-top:30px;white-space:nowrap}
.light .hero.dark-band{background:#080f1a;--text:#e9eef5;--muted:rgba(233,238,245,.62);--ink:#f4f6fa;--line2:rgba(190,205,228,.22);color:#e9eef5}
.light .hero.dark-band em{color:#f3c66b}
.light .top{background:color-mix(in srgb,#fbfbfa 85%,transparent)}
.light .card{border-radius:4px}.light .btn,.light .cta{border-radius:3px}.light .scenes button{border-radius:8px}
@media (max-width:1180px){.menu-b{display:flex}.top .cta{margin-left:0}.top nav{display:none;position:absolute;left:0;right:0;top:100%;flex-direction:column;align-items:stretch;gap:0;padding:8px 16px 18px;background:color-mix(in srgb,var(--bg) 96%,transparent);backdrop-filter:blur(16px);border-bottom:1px solid var(--line);max-height:calc(100vh - 74px);overflow:auto}
.top.menu-open nav{display:flex;z-index:30;background:var(--bg)}.top nav>a{padding:14px 4px;border-top:1px solid var(--line);font-size:1.05rem}.dd{order:-1}.dd-b{display:none}.top nav .dd .dd-m,.top nav .dd.open .dd-m,.top nav .dd:hover .dd-m,.top nav .dd:focus-within .dd-m{position:static;transform:none;opacity:1;visibility:visible;min-width:0;padding:0;border:0;background:none;box-shadow:none;backdrop-filter:none;transition:none}.top .dd-m a{padding:12px 4px;border-top:1px solid var(--line);border-radius:0}.dd-m a:first-child{border-top:0}
.cta{margin-left:auto}}
@media (max-width:960px){.hero .wrap,.contact .wrap{grid-template-columns:1fr;gap:40px}.grid4{grid-template-columns:1fr 1fr}.hero{padding:40px 0 64px}section{padding:64px 0}}
@media (max-width:560px){.fx .hero{padding-bottom:24px}.fx section.demo-sec{padding-top:40px}.grid4{grid-template-columns:1fr}.facts{grid-template-columns:repeat(3,1fr);gap:12px}.facts b{font-size:1.1rem}.scenes{grid-template-columns:repeat(3,1fr)}.btn{width:100%}.top .logo{height:36px}.cta{padding:9px 10px 9px 16px;font-size:.88rem}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.reveal span{opacity:1}}
"""


DEMO_CSS = open(os.path.join(HERE, "demo.css")).read()
DEMO_JS = open(os.path.join(HERE, "graf.js")).read() + open(os.path.join(HERE, "demo.js")).read()
_cfg = json.load(open(os.path.join(OUT, "kuca3d", "kuca3d-config.json")))
_cfg.update({"transparent": True, "show_labels": True, "show_bar": True, "show_info": False, "zoom": 1.0, "lawn": True})
NAVB = [("home", "home", "Početna"), ("cams", "cam", "Kamere"), ("light", "bulb", "Rasvjeta"), ("music", "music", "Glazba"), ("more", "dots", "Više")]
_IC = {"cam": "M3 7h12v10H3zM15 10l6-3v10l-6-3", "home": "M3 11l9-7 9 7v9h-6v-6H9v6H3z", "grid": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z",
       "bulb": "M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9V16h7v-2.1A6 6 0 0 0 12 3z",
       "mic": "M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5 11a7 7 0 0 0 14 0M12 18v3M8 21h8",
 "music": "M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z",
       "dots": "M5 5h2v2H5zM11 5h2v2h-2zM17 5h2v2h-2zM5 11h2v2H5zM11 11h2v2h-2zM17 11h2v2h-2zM5 17h2v2H5zM11 17h2v2h-2zM17 17h2v2h-2z"}
DEMO = f"""<section class="demo-sec" id="demo-sekcija" data-shape="dust"><div class="wrap">
<div class="head"><div><span class="label">Isprobajte</span><h2 style="margin-top:14px">Upravljajte kućom s mobitela</h2></div>
<p>Aplikacija na mobitelu i zidni zaslon kakve dobiju naši klijenti, povezani s kućom iznad. Upalite svjetlo, spustite rolete ili odaberite scenu i pogledajte što se događa na kući. Demo radi samo u vašem pregledniku.</p></div>
<div class="demo-stage tabmode" id="demo">
<div class="house-slot" aria-hidden="true"></div>
<div class="devices"><div class="dev-tabs" role="tablist"><button role="tab" data-dev="tab" aria-selected="true">Zidni zaslon</button><button role="tab" data-dev="ph" aria-selected="false">Mobitel</button></div>
<div class="tab-col dev" data-devpane="tab"><div class="tab-wrap" id="tabwrap"><div class="tab" id="tablet" aria-label="Demo zidnog zaslona"><div class="tb-in"><nav class="tb-nav"></nav><div class="tb-body"></div><div class="tb-pop" hidden></div></div></div></div><p class="tab-hint">Zidni zaslon u kući · sve se može kliknuti</p></div>
<div class="ph dev" data-devpane="ph" hidden aria-label="Demo aplikacije"><div class="ph-in"><div class="ph-notch"></div><div class="ph-screen" aria-live="polite"></div>
<nav class="ph-nav">{''.join(f'<button data-tab="{k}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{_IC[i]}"/></svg>{n}</button>' for k, i, n in NAVB)}</nav></div></div>
</div></div></div>
<script type="application/json" id="kuca3d-cfg">{json.dumps(_cfg)}</script></section>
"""

ICONS = {"net": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0"/><path d="M3 3l18 18"/></svg>',
         "sub": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/><path d="M3 21L21 3"/></svg>',
         "free": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M8 12h8M12 8v8"/><circle cx="12" cy="12" r="9"/></svg>',
         "home": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 11l9-7 9 7v9H3z"/><rect x="9" y="13" width="6" height="7"/></svg>'}

SOL = [("pametna-kuca", "Pametna kuća", "Rasvjeta, rolete, grijanje i scene. Radi u kući, bez pretplate."),
       ("video-nadzor-i-portafoni", "Video nadzor i portafoni", "Kamere za kuće, zgrade i firme, portafon s pozivom na mobitel."),
       ("alarmni-sustav", "Alarmni sustav Ajax", "Bežični alarm bez štemanja, obavijesti na mobitel."),
       ("mrezna-oprema", "Mrežna oprema Ubiquiti", "Wi-Fi za cijeli objekt, odvojene mreže za kamere i goste.")]
NAV2 = [("za-investitore", "Za investitore"), ("kako-radimo", "Kako radimo"), ("privatnost", "Privatnost"), ("blog", "Blog"), ("o-nama", "O nama")]


NAVS = {"pametna-kuca": "Pametna kuća", "video-nadzor-i-portafoni": "Video nadzor", "alarmni-sustav": "Alarm Ajax", "mrezna-oprema": "Mreža"}


NIC = {"bulb": "M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z",
 "therm": "M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0z", "bolt": "M13 2 4 14h7l-1 8 9-12h-7z",
 "home": "M3 11l9-7 9 7M5 10v10h14V10", "q": "M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z",
 "build": "M4 21V9l8-5 8 5v12M9 21v-6h6v6", "play": "M5 3l14 9-14 9z", "steps": "M4 6h16M4 12h10M4 18h6",
 "cam": "M3 7h12v10H3zM15 10l6-3v10l-6-3", "door": "M6 21V3h12v18M14 12h.01M3 21h18", "shield": "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z",
 "box": "M3 7l9-4 9 4-9 4zM3 7v10l9 4 9-4V7M12 11v10", "wave": "M2 12h3l2-5 3 10 3-12 3 9 2-2h4", "lock": "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4",
 "wifi": "M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M12 19.5h.01", "net": "M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01",
 "blind": "M4 4h16M5 4v12h14V4M5 8h14M5 12h14M12 16v4", "tool": "M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z", "key": "M15 7a4 4 0 1 1-3.9 5H3v3h3v3h3v-3h2.1A4 4 0 0 1 15 7zM16 10h.01",
 "music": "M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z", "moon": "M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z", "sun": "M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4",
 "tel": "M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"}
MEGA = [
 ("Pametna kuća", "pametna-kuca", [
   ("Sustav", [("home", "Pametna kuća: pregled", "pametna-kuca.html"), ("bulb", "Pametna rasvjeta", "pametna-rasvjeta.html"), ("blind", "Rolete i žaluzine", "rolete-i-zaluzine.html"), ("therm", "Grijanje i klima", "grijanje-i-klima.html")]),
   ("Prije ugradnje", [("build", "Novogradnja ili postojeća kuća", "pametna-kuca.html#novogradnja"), ("net", "Lokalno, bez pretplate", "pametna-kuca.html#lokalno"), ("bolt", "Automatizacije", "pametna-kuca.html#automatizacije"), ("q", "Pitanja prije ugradnje", "pametna-kuca.html#pitanja")]),
   ("Podrška", [("play", "Demo aplikacije", "varijanta-3.html#demo-sekcija"), ("steps", "Kako radimo", "kako-radimo.html"), ("tool", "Servis i održavanje", "servis-i-odrzavanje.html")])]),
 ("Sigurnost", "", [
   ("Video nadzor", [("cam", "Kamere i snimač", "video-nadzor-i-portafoni.html#kamere"), ("q", "Što kamera smije snimati", "video-nadzor-i-portafoni.html#pravila"), ("lock", "Privatnost", "privatnost.html")]),
   ("Portafoni", [("door", "IP video portafoni", "video-nadzor-i-portafoni.html#portafon"), ("build", "Portafon za zgradu", "video-nadzor-i-portafoni.html#portafon-vrste")]),
   ("Pametne brave", [("key", "Pametne brave", "pametne-brave.html"), ("q", "Načini otključavanja", "pametne-brave.html#nacini")]),
   ("Alarm Ajax", [("shield", "Bežični alarm", "alarmni-sustav.html"), ("box", "Primjer kompleta za stan", "alarmni-sustav.html#komplet"), ("wave", "Ugradnja bez štemanja", "alarmni-sustav.html#bezicno")])]),
 ("Mreža", "mrezna-oprema", [
   ("Ubiquiti oprema", [("wifi", "WiFi u cijeloj kući", "mrezna-oprema.html")])]),
]
SEC_OF = {"pametna-kuca": 0, "pametna-rasvjeta": 0, "rolete-i-zaluzine": 0, "grijanje-i-klima": 0, "servis-i-odrzavanje": 0, "pametne-brave": 1, "video-nadzor-i-portafoni": 1, "alarmni-sustav": 1, "privatnost": 1}
TEL = "+385 98 802 490"


def _ic(n):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{NIC[n]}"/></svg>'


def nav_html(slug="", href=lambda s: f"{s}.html"):
    cur = lambda s: ' aria-current="page"' if s == slug else ''
    home = '<a class="nl" href="varijanta-3.html"' + (' aria-current="page"' if slug == "" else '') + '>Početna</a>'
    mm = ""
    for i, (t, main, groups) in enumerate(MEGA):
        if len(groups) == 1 and main:
            mm += f'<a class="nl" href="{href(main)}"{cur(main)}>{t}</a>'
            continue
        cols = "".join(f'<div class="mg"><b>{g}</b>' + "".join(f'<a href="{u}">{_ic(ic)}<span>{n}</span></a>' for ic, n, u in links) + '</div>' for g, links in groups)
        on = ' cur' if SEC_OF.get(slug) == i else ''
        mm += f'<div class="md{on}"><button class="md-b" type="button" aria-expanded="false">{t}<i aria-hidden="true"></i></button><div class="md-m"><div class="md-in">{cols}</div></div></div>'
    rest = "".join(f'<a class="nl" href="{href(s)}"{cur(s)}>{n}</a>' for s, n in NAV2 if s != "privatnost")
    rest += '<a class="nl mob" href="kontakt.html">Kontakt</a>'
    tel = f'<a class="m-tel mob" href="tel:{TEL.replace(" ", "")}">{_ic("tel")}<span>{TEL}</span></a>'
    return (f'<a class="tel-b" href="tel:{TEL.replace(" ", "")}" aria-label="Nazovite nas">{_ic("tel")}</a>'
            f'<button class="menu-b" type="button" aria-label="Izbornik" aria-expanded="false"><i></i><i></i><i></i></button><nav>{home}{mm}{rest}{tel}</nav>')


NAV_JS = """<script>(function(){var h=document.querySelector('.top');if(!h)return;var mb=h.querySelector('.menu-b'),mds=[].slice.call(h.querySelectorAll('.md'));
function close(x){mds.forEach(function(m){if(m!==x){m.classList.remove('open');m.querySelector('.md-b').setAttribute('aria-expanded','false');}});}
mds.forEach(function(m){var b=m.querySelector('.md-b');b.addEventListener('click',function(e){e.stopPropagation();var o=!m.classList.contains('open');close(m);m.classList.toggle('open',o);b.setAttribute('aria-expanded',o?'true':'false');});});
if(mb){mb.addEventListener('click',function(e){e.stopPropagation();var o=!h.classList.contains('menu-open');h.classList.toggle('menu-open',o);document.documentElement.classList.toggle('menu-lock',o);mb.setAttribute('aria-expanded',o?'true':'false');});}
function shut(){close(null);h.classList.remove('menu-open');document.documentElement.classList.remove('menu-lock');if(mb)mb.setAttribute('aria-expanded','false');}
[].forEach.call(h.querySelectorAll('nav a'),function(a){a.addEventListener('click',shut);});
document.addEventListener('click',function(e){if(!h.contains(e.target))shut();});
document.addEventListener('keydown',function(e){if(e.key==='Escape')shut();});})();</script>"""


def page(theme, name, ghost=False, particles=False, dark_band=False):
    lg = LOGO_DARK if theme == "dark" else LOGO_LIGHT
    hero_cls = "hero dark-band" if dark_band else "hero"
    body = f"""<header class="top"><div class="wrap"><a href="#">{lg}</a>
{nav_html()}
<a class="cta" href="#kontakt">Besplatan dolazak <i>↗</i></a></div></header>
<main>
<div class="{hero_cls}">{'<canvas id="cestice" aria-hidden="true"></canvas>' if particles else ''}{'<div class="ghost" aria-hidden="true">FIEL</div>' if ghost else ''}
<div class="wrap"><div>
<span class="label">Zagreb i okolica</span>
<h1 style="margin-top:18px">Pametna kuća bez pretplate i bez vezanosti uz <em>jednog proizvođača.</em></h1>
<p class="lead">Projektiramo i ugrađujemo pametne instalacije, video nadzor i portafone za stambene zgrade, kuće i poslovne prostore. Sustav radi u vašem objektu, i kad internet ne radi.</p>
<div class="row"><a class="btn gold" href="kontakt.html#upit">Dogovorite besplatan dolazak</a><a class="btn" href="#">Za investitore</a></div>
<p class="incl">Na besplatnom dolasku pregledamo objekt i kažemo što je moguće ugraditi.</p>
<div class="facts"><div><b>2 god.</b><small>jamstvo i besplatno održavanje</small></div><div><b>0 €</b><small>dolazak i ponuda</small></div><div><b>1 ekipa</b><small>projekt, ugradnja i održavanje</small></div></div>
</div>{APP}</div></div>
<section><div class="wrap"><span class="label">Zašto lokalno</span>
<p class="manifest {'reveal' if particles else ''}" style="margin-top:18px">Pametna kuća ne smije stati kad padne internet ili kad proizvođač promijeni uvjete. Zato sve radi na uređaju u vašem objektu.</p>
<div class="grid4">
<div class="card"><div class="icon">{ICONS['net']}</div><h3>Radi bez interneta</h3><p>Rasvjeta, rolete, grijanje i vlastiti alarm rade u objektu i bez interneta. Za upravljanje izvan kuće i obavijesti na mobitel potrebna je internetska veza.</p></div>
<div class="card"><div class="icon">{ICONS['sub']}</div><h3>Bez pretplate</h3><p>Za rad sustava ne plaćate ništa mjesečno.</p></div>
<div class="card"><div class="icon">{ICONS['free']}</div><h3>Bez vezanosti</h3><p>Ako proizvođač ukine uređaj ili aplikaciju, mijenja se samo taj uređaj, a ne cijeli sustav.</p></div>
<div class="card"><div class="icon">{ICONS['home']}</div><h3>Podaci kod vas</h3><p>Snimke kamera i podaci spremaju se u objektu.</p></div>
</div></div></section>
<section class="band"><div class="wrap"><span class="label">Kako radimo</span><h2 style="margin-top:14px">Od prvog razgovora <em>do predaje</em></h2>
<div class="grid4">
<div class="card"><span class="n">01</span><h3>Dolazak</h3><p>Pogledamo objekt i dogovorimo što vam treba. Besplatno.</p></div>
<div class="card"><span class="n">02</span><h3>Projekt i ponuda</h3><p>Točna ponuda s popisom opreme i radova.</p></div>
<div class="card"><span class="n">03</span><h3>Ugradnja</h3><p>Ugradimo, povežemo i podesimo sustav.</p></div>
<div class="card"><span class="n">04</span><h3>Predaja i podrška</h3><p>Pokažemo kako se koristi i predamo dokumentaciju i pristup. Sustav je vaš.</p></div>
</div></div></section>
<section class="contact" id="kontakt"><div class="wrap"><div><span class="label">Kontakt</span><h2 style="margin-top:14px">Recite nam što planirate</h2><a class="phone" href="tel:+38598802490">+385 98 802 490</a></div>
<div class="row" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn gold" href="tel:+38598802490">Nazovite</a><a class="btn" href="#">Pošaljite upit</a><a class="btn" href="kontakt.html#prikaz-upit">Dogovorite prikaz sustava</a></div><p class="prikaz-note">Prije odluke možemo vam pokazati kako sustav radi, na tabletu na sastanku ili kratkim videopozivom.</p></div></section>
</main>
<footer><div class="wrap">© 2026 Fiel Node d.o.o. · Rušiščak 5b, Zagreb · <a href="privatnost.html" style="color:inherit">Privatnost i sigurnost</a> · <a href="blog.html" style="color:inherit">Blog</a> · <a href="pravila-privatnosti.html" style="color:inherit">Pravila privatnosti</a>{'<div class="big" aria-hidden="true">FIEL</div>' if ghost else ''}</div></footer>
<script>{JS}{PARTICLES if particles else ''}</script>"""
    return f"""<!doctype html><html lang="hr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{name} | Fiel Node</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,300;0,400;0,500;1,500&family=Source+Sans+3:wght@400;600&family=IBM+Plex+Mono:wght@500&family=Orbitron:wght@500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body class="{theme}">{body}{NAV_JS}</body></html>"""


def page3():
    html = page("dark", "Pametna kuća, video nadzor i alarmi, Zagreb", ghost=True)
    html = html.replace(APP, '<div class="hero-house"><div class="house"><div class="house-load">UČITAVAM</div><span class="house-hint">Prizemlje i Kat gore desno: pogled u sobe, klik pali svjetlo</span></div><div class="hero-scenes" role="group" aria-label="Scene"><span>Isprobajte:</span><button title="rolete gore, alarm isključen, kuhinja upaljena" data-hscene="jutro">Dobro jutro</button><button title="sve ugašeno, rolete dolje, noćni alarm" data-hscene="noc">Laku noć</button><button title="TV traka prigušena, rolete u dnevnom dolje" data-hscene="film" class="nomob">Film</button><button title="sve ugašeno, alarm i simulacija prisutnosti" data-hscene="van" class="nomob">Odlazak</button></div><div class="hero-quick" role="group" aria-label="Brze radnje"><button data-hq="kapija">Otvori kapiju</button><button data-hq="gore">Podigni sve žaluzine</button><button data-hq="dolje">Spusti sve žaluzine</button></div></div>')
    html = html.replace('.hero .wrap{display:grid;grid-template-columns:1fr 1.05fr;', '.hero .wrap{display:grid;grid-template-columns:.78fr 1.22fr;')
    html = html.replace(LOGO_DARK, '<img class="logo logo-img" src="fiel-logo.svg" alt="Fiel Node d.o.o." width="1222" height="600">', 1)
    html = html.replace('</style>', THEME_CSS+NAV_CSS+'</style>', 1).replace('</head>', THEME_JS+'</head>', 1)
    html = html.replace('</style>', '.quote blockquote{font:300 clamp(1.5rem,2.6vw,2.3rem)/1.35 Jost,sans-serif;color:var(--ink);margin:18px 0 14px;max-width:30em}.quote .q-who{color:var(--muted);font:500 .8rem \'IBM Plex Mono\',monospace;letter-spacing:.12em;text-transform:uppercase;margin-bottom:12px}.sol-nav{display:none}@media (max-width:700px){.fx .sol-list{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px!important;padding-bottom:6px;scrollbar-width:none;margin:0 -20px;padding-left:20px;padding-right:20px;scroll-padding:0 20px}.fx .sol-list::-webkit-scrollbar{display:none}.fx .sol-list [data-s]{flex:0 0 78%;scroll-snap-align:start;padding:18px!important}.sol-nav{display:flex;align-items:center;gap:10px;margin-top:12px}.sol-nav button{width:40px;height:40px;border-radius:50%;border:1px solid var(--line2);background:rgba(17,29,48,.8);color:var(--ink);font-size:1.4rem;line-height:1;cursor:pointer}.sol-dots{display:flex;gap:6px;flex:1;justify-content:center}.sol-dots i{width:7px;height:7px;border-radius:50%;background:var(--line2)}.sol-dots i.on{background:var(--gold);width:18px;border-radius:9px}}html,body{overflow-x:clip}.pgh{overflow-x:clip}.mslot{display:none}.incl{color:var(--muted);font-size:.95rem;margin-top:14px;max-width:30em}@media (max-width:700px){.mslot{display:block;height:min(36vw,150px);margin:4px 0}.sol .wrap{gap:10px}.sol-list{grid-template-columns:1fr!important;gap:8px}.sol-list [data-s]{padding:14px 16px!important}.sol-list .sol-more{opacity:1}.band-slot{height:min(32vw,140px)}}.fx .top,.fx .top.scrolled{z-index:50;background:#070d17;backdrop-filter:none;-webkit-backdrop-filter:none;box-shadow:0 10px 30px -12px rgba(0,0,0,.8)}.fx .contact .wrap{grid-template-columns:minmax(0,600px);align-items:start;gap:28px}.fx .contact .row{margin-top:4px}.fx .contact{min-height:420px}.top .logo-img{height:68px;width:auto;display:block}.top .wrap{height:86px}@media (max-width:560px){.top .logo-img{height:50px}.top .wrap{height:70px}}</style>', 1)
    html = html.replace('<a class="btn" href="#">Za investitore</a>', '<a class="btn" href="#demo-sekcija">Isprobajte cijeli demo ↓</a>', 1)
    html = html.replace('<section><div class="wrap"><span class="label">Zašto lokalno</span>', DEMO + '<section><div class="wrap"><span class="label">Zašto lokalno</span>', 1)
    html = html.replace('</style>', DEMO_CSS + '</style>', 1)
    html = html.replace('</body>', '<script>' + DEMO_JS + '</script></body>')
    html = html.replace('<body class="dark">','<body class="dark fx"><canvas id="fx" aria-hidden="true"></canvas>')
    html = html.replace('</style>', FX_CSS + '</style>')
    html = html.replace('<div class="hero">','<div class="hero" data-shape="dust" data-x="0"><div class="glow-beam" aria-hidden="true"></div>')
    html = html.replace('<section><div class="wrap"><span class="label">Zašto lokalno</span>','<section data-shape="dust"><div class="wrap"><span class="label">Zašto lokalno</span>')
    html = html.replace('class="manifest "','class="manifest reveal"')
    html = html.replace('<div class="card">','<div class="card up">')
    sol = """<section class="sol" data-shape="villa" data-x="-2.6"><div class="wrap"><div><span class="label">Usluge</span><h2 style="margin-top:14px">Što ugrađujemo</h2>
<p style="color:var(--muted);margin-top:16px;max-width:28em">Gradite stambenu zgradu? <a href="za-investitore.html" style="color:var(--gold)">Pogledajte stranicu za investitore ↗</a></p></div>
<div class="mslot" aria-hidden="true"></div>
<div class="sol-list">
<a data-s="villa" class="act" href="pametna-kuca.html"><b>Pametna kuća</b><span>Rasvjeta, rolete, grijanje, vlastiti alarm i brave, na zidnom zaslonu, mobitelu i glasom na hrvatskom.</span><i class="sol-more">Pametna kuća ↗</i></a>
<a data-s="cam" href="video-nadzor-i-portafoni.html#kamere"><b>Video nadzor</b><span>Kamere sa snimačem u objektu, pregled uživo i snimki na mobitelu.</span><i class="sol-more">Video nadzor ↗</i></a>
<a data-s="eye" href="video-nadzor-i-portafoni.html#portafon"><b>IP portafoni</b><span>Video poziv s ulaza na zaslon u kući i na mobitel.</span><i class="sol-more">Portafoni ↗</i></a>
<a data-s="door" href="pametne-brave.html"><b>Pametne brave</b><span>Otisak prsta, šifra, kartica ili mobitel, s popisom ulazaka.</span><i class="sol-more">Pametne brave ↗</i></a>
<a data-s="door" href="alarmni-sustav.html"><b>Samostalni alarm Ajax</b><span>Bežični alarm za objekte bez pametne kuće.</span><i class="sol-more">Alarm Ajax ↗</i></a>
<a data-s="zgrada" href="mrezna-oprema.html"><b>Mreža i Wi-Fi</b><span>Ubiquiti mreža i Wi-Fi za cijeli objekt i dvorište.</span><i class="sol-more">Mrežna oprema ↗</i></a>
</div>
<div class="sol-nav" aria-hidden="true"><button type="button" data-sol="-1" tabindex="-1">‹</button><span class="sol-dots"></span><button type="button" data-sol="1" tabindex="-1">›</button></div></div></section>"""
    html = html.replace('<section class="band">', sol + '\n<section class="band" data-shape="villa" data-x="2.6">')
    html = html.replace('<section class="band" data-shape="villa" data-x="2.6"><div class="wrap"><span class="label">Kako radimo</span><h2 style="margin-top:14px">Od prvog razgovora <em>do predaje</em></h2>','<section class="band" data-shape="villa" data-x="2.6"><div class="wrap"><span class="label">Kako radimo</span><h2 style="margin-top:14px">Od prvog razgovora <em>do predaje</em></h2><div class="mslot band-slot" aria-hidden="true"></div>',1)
    html = html.replace('<section class="contact" id="kontakt">','<section class="quote" data-shape="dust"><div class="wrap"><span class="label">Iskustvo klijenta</span><blockquote>„Ovdje dolazi izjava stvarnog klijenta ili arhitekta, u dvije do tri rečenice.”</blockquote><p class="q-who">Ime i prezime · mjesto ili vrsta objekta</p><p><span class="check">Čeka stvarnu izjavu: tekst, ime i mjesto, uz dopuštenje osobe</span></p></div></section><section class="contact" id="kontakt" data-shape="villa" data-x="2.9" data-mshape="dust">')
    html = html.replace('<script>','<script src="three.min.js"></script><script>', 1)
    html = html.replace('</script></body>', THREE_FX + '</script></body>')
    return html

open(os.path.join(OUT, "varijanta-1.html"), "w").write(page("dark", "Varijanta 1: Noćni tlocrt", ghost=True))
open(os.path.join(OUT, "varijanta-2.html"), "w").write(page("light", "Varijanta 2: Svijetla s tamnim vrhom", dark_band=True))
open(os.path.join(OUT, "varijanta-3.html"), "w").write(page3())
print("ok")
