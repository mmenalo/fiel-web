/* Interaktivni primjer rasporeda grijanja (samo u pregledniku, ništa se ne sprema) */
(function(){
var el=document.getElementById('grijanje-demo');if(!el)return;
var R=[
 {n:'Dnevni boravak',c:21.6,on:true,s:[[0,6,20],[6,22,21.5],[22,24,20]]},
 {n:'Kuhinja',c:21.2,on:true,s:[[0,6,19.5],[6,21,21],[21,24,19.5]]},
 {n:'Kupaonica',c:22.4,on:true,s:[[0,5,21],[5,8,23.5],[8,19,21],[19,22,23.5],[22,24,21]]},
 {n:'Spavaća soba',c:20.1,on:true,s:[[0,6,19],[6,8,20.5],[8,21,19],[21,24,20]]},
 {n:'Dječja soba',c:21.0,on:true,s:[[0,7,20.5],[7,14,19.5],[14,21,21.5],[21,24,20.5]]},
 {n:'Ured',c:20.4,on:true,s:[[0,8,18],[8,17,21.5],[17,24,18]]}
];
var all=true,sel=null,winOpen=false,graph=null;
function f(v){return (Math.round(v*10)/10).toFixed(1).replace('.0','').replace('.',',');}
function hh(h){return ('0'+h).slice(-2)+':00';}
function col(t){var x=Math.max(0,Math.min(1,(t-17)/8)),c=[[59,130,246],[52,168,140],[107,170,80],[214,170,60],[245,110,60]],i=Math.min(3,Math.floor(x*4)),u=x*4-i,a=c[i],b=c[i+1];return 'rgb('+a.map(function(v,j){return Math.round(v+(b[j]-v)*u);}).join(',')+')';}
function now(){var d=new Date();return d.getHours()+d.getMinutes()/60;}
function segAt(r,h){for(var i=0;i<r.s.length;i++)if(h>=r.s[i][0]&&h<r.s[i][1])return i;return r.s.length-1;}
function tgt(r){return r.s[segAt(r,now())][2];}
function act(r){return all&&r.on&&!winOpen;}
function nxt(r){var i=segAt(r,now());return i+1<r.s.length?hh(r.s[i+1][0]):hh(0);}
function render(){var h=now();
 var rows=R.map(function(r,ri){var on=act(r);
  var bar=r.s.map(function(s,si){var id=ri+':'+si;return '<button class="gd-seg'+(sel===id?' sel':'')+'" data-seg="'+id+'" style="flex:'+(s[1]-s[0])+';background:'+col(s[2])+'" title="'+hh(s[0])+' – '+hh(s[1])+'">'+((s[1]-s[0])>=2?f(s[2])+'°':'')+'</button>';}).join('');
  var ed='';if(sel&&+sel.split(':')[0]===ri){var si=+sel.split(':')[1],s=r.s[si],L=r.s.length;
   ed='<div class="gd-ed"><div class="gd-g"><small>Od</small><button data-t="a:-1"'+(si===0?' disabled':'')+'>−</button><b>'+hh(s[0])+'</b><button data-t="a:1"'+(si===0?' disabled':'')+'>+</button></div>'+
   '<div class="gd-g"><small>Do</small><button data-t="b:-1"'+(si===L-1?' disabled':'')+'>−</button><b>'+hh(s[1])+'</b><button data-t="b:1"'+(si===L-1?' disabled':'')+'>+</button></div>'+
   '<div class="gd-g"><small>Temperatura</small><button data-t="c:-0.5">−</button><b>'+f(s[2])+' °C</b><button data-t="c:0.5">+</button></div>'+
   '<div class="gd-g gd-x"><button class="txt" data-t="split"'+((s[1]-s[0])<2?' disabled':'')+'>Podijeli</button><button class="txt" data-t="del"'+(L<2?' disabled':'')+'>Ukloni</button><button class="txt" data-t="x">Gotovo</button></div></div>';}
  return '<div class="gd-row'+(on?'':' off')+'"><div class="gd-rh"><button class="gd-name" data-graph="'+ri+'" title="Prikaži graf temperature">'+r.n+'</button><span>'+(on?'Sljedeća promjena '+nxt(r):(winOpen?'Prozor otvoren':'Isključeno'))+'</span><button class="gd-sw'+(r.on?' on':'')+'" data-room="'+ri+'" role="switch" aria-checked="'+r.on+'" aria-label="Grijanje '+r.n+'"><i></i></button></div>'+
   '<div class="gd-bar">'+bar+'<u style="left:'+(h/24*100)+'%"></u></div>'+ed+'</div>';}).join('');
 var temps=R.map(function(r,ri){var on=act(r);return '<div class="gd-tt'+(on?'':' off')+'"><span><button class="gd-name" data-graph="'+ri+'" title="Prikaži graf temperature">'+r.n+'</button><small>'+(on?(r.c<tgt(r)-0.2?'grije · ':'')+'cilj '+f(tgt(r))+' °C':'isključeno')+'</small></span><b>'+f(r.c)+' °C</b><div class="gd-pm"><button data-sp="'+ri+':-0.5" aria-label="Snizi cilj">−</button><button data-sp="'+ri+':0.5" aria-label="Povisi cilj">+</button></div></div>';}).join('');
 el.innerHTML='<div class="gd-top"><b>Grijanje</b><span>Vani 5,6 °C</span></div>'+
  '<button class="gd-ok'+(winOpen?' bad':'')+'" data-win>'+(winOpen?'Otvoren prozor u dnevnom boravku: grijanje stoji dok se ne zatvori':'Svi prozori i vrata zatvoreni')+'<small>'+(winOpen?'Kliknite da zatvorite':'Kliknite da otvorite prozor')+'</small></button>'+
  '<div class="gd-main"><div class="gd-card"><div class="gd-h">Raspored grijanja</div><div class="gd-hrs"><i>00</i><i>06</i><i>12</i><i>18</i><i>24</i></div>'+rows+
  '<small class="gd-hint">'+(sel?'Pomaknite početak i kraj razdoblja, promijenite temperaturu ili podijelite razdoblje na dva.':'Kliknite razdoblje u rasporedu da ga promijenite.')+'</small></div>'+
  '<div class="gd-col"><div class="gd-card"><div class="gd-h">Trenutne temperature</div>'+temps+'</div>'+
  '<div class="gd-card"><div class="gd-h">Cijela kuća<small>'+(all?'Grijanje uključeno':'Grijanje isključeno')+'</small></div><button class="gd-all'+(all?'':' on')+'" data-all>'+(all?'Isključi grijanje':'Uključi grijanje')+'</button></div></div></div>'+
  (graph!=null?(function(r){return '<div class="gd-gr" role="dialog" aria-label="Graf temperature"><div class="gd-grc"><div class="gd-h">'+r.n+' · zadnja 24 h<button class="gd-gx" data-gx>✕ Zatvori</button></div><div class="gd-grn"><b>'+f(r.c)+' °C</b><span>sada · cilj '+f(tgt(r))+' °C</span></div>'+fielGraf(r.s,r.c,graph+1,act(r))+'</div></div>';})(R[graph]):'');}
el.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||b.disabled)return;var d=b.dataset;
 if(d.gx!=null){graph=null;}
 else if(d.graph!=null){graph=+d.graph;}
 else if(d.seg){sel=sel===d.seg?null:d.seg;}
 else if(d.room!=null){R[+d.room].on=!R[+d.room].on;}
 else if(d.all!=null){all=!all;}
 else if(d.win!=null){winOpen=!winOpen;}
 else if(d.sp){var q=d.sp.split(':'),r=R[+q[0]],s=r.s[segAt(r,now())];s[2]=Math.max(16,Math.min(28,s[2]+ +q[1]));}
 else if(d.t&&sel){var ri=+sel.split(':')[0],si=+sel.split(':')[1],r=R[ri],s=r.s[si],p=r.s[si-1],n=r.s[si+1];
  if(d.t==='x')sel=null;
  else if(d.t==='split'){var m=Math.round((s[0]+s[1])/2);r.s.splice(si+1,0,[m,s[1],s[2]]);s[1]=m;sel=ri+':'+(si+1);}
  else if(d.t==='del'){if(p){p[1]=s[1];}else{n[0]=s[0];}r.s.splice(si,1);sel=null;}
  else{var k=d.t.split(':'),v=+k[1];
   if(k[0]==='c')s[2]=Math.max(16,Math.min(28,s[2]+v));
   else if(k[0]==='a'&&p){var na=s[0]+v;if(na>p[0]&&na<s[1]){s[0]=na;p[1]=na;}}
   else if(k[0]==='b'&&n){var nb=s[1]+v;if(nb>s[0]&&nb<n[1]){s[1]=nb;n[0]=nb;}}}}
 render();});
el.addEventListener('click',function(e){if(e.target.classList&&e.target.classList.contains('gd-gr')){graph=null;render();}});
setInterval(function(){R.forEach(function(r){var g=act(r)?tgt(r):17.5;r.c+=(g-r.c)*0.06;});render();},2500);
render();})();
