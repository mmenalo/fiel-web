/* Interaktivni primjer zaslona rasvjete (samo u pregledniku, ništa se ne sprema) */
(function(){
var el=document.getElementById('rasvjeta-demo');if(!el)return;
/* [ime, dim(true/false), boja(true/false), upaljeno, %, boja] */
var F={p:{n:'Prizemlje',L:[['Strop dnevni',1,0,1,60],['Strop blagovaonica',1,0,1,80],['Skrivena rasvjeta',0,0,1],['Reflektori dnevni',1,0,1,50],['Strop u boji',1,1,0,70,'#8b7cf6'],['TV traka',1,1,1,5,'#f59e0b'],['Kuhinja',0,0,1],['Traka kuhinja',1,1,1,100,'#fde68a'],['Otok kuhinja',1,0,0,70],['Hodnik',0,0,0],['Traka ormar',1,1,1,100,'#fde68a'],['Kupaonica',0,0,0],['Ostava',0,0,0]]},
 k:{n:'Kat',L:[['Spavaća soba',1,0,0,40],['Noćna lampa',1,1,0,20,'#fbbf24'],['Dječja soba',1,1,1,70,'#93c5fd'],['Ured',1,0,1,90],['Hodnik kat',0,0,1],['Kupaonica kat',1,0,0,100],['Ogledalo',0,0,0],['Garderoba',0,0,0]]},
 v:{n:'Vanjska',L:[['Ulaz',0,0,1],['Fasada',1,0,1,60],['Stupići prilaz',0,0,1],['Terasa',1,0,0,80],['Bazen',1,1,1,100,'#22d3ee'],['Vrt',0,0,0],['Kapija',0,0,1]]}};
var fl='p',pick=null,scene='',COLS=['#fde68a','#fbbf24','#f59e0b','#f87171','#f472b6','#8b7cf6','#93c5fd','#22d3ee','#4ade80'];
var IC={p:'M3 11l9-7 9 7v9h-6v-6H9v6H3z',k:'M4 20h16M6 20V9l6-5 6 5v11M10 20v-5h4v5',v:'M12 3v3M5 6l2 2M19 6l-2 2M7 14a5 5 0 0110 0zM3 18h18',b:'M9 18h6M10 21h4M12 3a6 6 0 00-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0012 3z',sun:'M12 7a5 5 0 100 10 5 5 0 000-10zM12 1v2M12 21v2M4 4l1.5 1.5M18.5 18.5L20 20M1 12h2M21 12h2M4 20l1.5-1.5M18.5 5.5L20 4',pal:'M12 3a9 9 0 100 18c1 0 1.5-.7 1.5-1.5 0-.4-.2-.8-.4-1.1-.3-.3-.4-.7-.4-1.1 0-.8.7-1.5 1.5-1.5H16a5 5 0 005-5c0-4.4-4-7.8-9-7.8z',tv:'M3 6h18v11H3zM8 21h8',film:'M4 4h16v16H4zM8 4v16M16 4v16M4 9h4M16 9h4M4 15h4M16 15h4',max:'M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M5 19l3-3M16 8l3-3',hrt:'M12 20s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.5-7 10-7 10z',off:'M12 3v8M6.4 6.4a8 8 0 1011.2 0'};
function I(k){return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+IC[k]+'"/></svg>';}
function cnt(f){return F[f].L.filter(function(l){return l[3];}).length;}
function row(l,i){var id=fl+':'+i,on=l[3],c=l[5]||'#f3c66b';
 var h='<div class="rd-l'+(on?' on':'')+'"><span class="rd-ic" style="'+(on?'color:'+c+';filter:drop-shadow(0 0 6px '+c+')':'')+'">'+I('b')+'</span><b>'+l[0]+'</b>'+(l[1]&&on?'<span class="rd-pc">'+l[4]+' %</span>':'')+
  (l[2]?'<button class="rd-cb" data-pick="'+id+':c" aria-label="Boja" style="background:conic-gradient(#f87171,#fbbf24,#4ade80,#22d3ee,#8b7cf6,#f472b6,#f87171)">'+I('pal')+'</button>':l[1]?'<button class="rd-db" data-pick="'+id+':d" aria-label="Jačina">'+I('sun')+'</button>':'')+
  '<button class="rd-sw'+(on?' on':'')+'" data-tog="'+id+'" role="switch" aria-checked="'+(on?'true':'false')+'" aria-label="'+l[0]+'"><i></i></button></div>';
 if(pick&&pick.indexOf(id+':')===0){h+='<div class="rd-pk">'+(l[1]?'<label>Jačina<input type="range" min="1" max="100" value="'+l[4]+'" data-dim="'+id+'"><span>'+l[4]+' %</span></label>':'')+
  (pick.slice(-1)==='c'?'<div class="rd-cols">'+COLS.map(function(x){return '<button data-col="'+id+':'+x+'" style="background:'+x+'" class="'+(l[5]===x?'sel':'')+'" aria-label="Boja"></button>';}).join('')+'</div>':'')+'<button class="rd-x" data-pick="x">Gotovo</button></div>';}
 return h;}
function render(){var L=F[fl].L,half=Math.ceil(L.length/2),n=cnt(fl),act=document.activeElement&&document.activeElement.dataset&&document.activeElement.dataset.dim;
 el.innerHTML='<div class="rd-top"><span class="rd-ti">'+I('b')+'<b>Rasvjeta</b><small>'+n+' upaljeno · '+F[fl].n.toLowerCase()+'</small></span></div>'+
 '<div class="rd-bar"><div class="rd-tabs">'+['p','k','v'].map(function(f){return '<button data-fl="'+f+'" class="'+(fl===f?'on':'')+'">'+I(f)+F[f].n+'<em>'+cnt(f)+'</em></button>';}).join('')+'</div>'+
 '<button class="rd-alloff" data-all="'+fl+'">'+I('off')+(n?'Ugasi ':'Upali ')+F[fl].n.toLowerCase()+'</button></div>'+
 '<div class="rd-cols2"><div class="rd-card">'+L.slice(0,half).map(row).join('')+'</div><div class="rd-card">'+L.slice(half).map(function(l,i){return row(l,i+half);}).join('')+'</div></div>'+
 '<div class="rd-sc">'+[['tv','Gledanje TV-a','tv'],['film','Film','film'],['max','Maksimalno','max'],['rom','Romantika','hrt']].map(function(s){return '<button data-sc="'+s[0]+'" class="'+(scene===s[0]?'on':'')+'">'+I(s[2])+s[1]+'</button>';}).join('')+'</div>';
 if(act){var r=el.querySelector('[data-dim="'+act+'"]');if(r)r.focus();}}
function L(id){var q=id.split(':');return F[q[0]].L[+q[1]];}
var SC={tv:{on:['Strop dnevni:20','TV traka:30:#8b7cf6','Skrivena rasvjeta']},film:{on:['TV traka:10:#8b7cf6']},max:{all:1},rom:{on:['Strop u boji:25:#f472b6','Skrivena rasvjeta','TV traka:15:#f87171','Reflektori dnevni:15']}};
function scn(k){scene=scene===k?'':k;var P=F.p.L;if(!scene){render();return;}var s=SC[k];
 P.forEach(function(l){l[3]=s.all?1:0;if(s.all&&l[1])l[4]=100;});
 (s.on||[]).forEach(function(d){var q=d.split(':');P.forEach(function(l){if(l[0]===q[0]){l[3]=1;if(q[1])l[4]=+q[1];if(q[2])l[5]=q[2];}});});fl='p';render();}
el.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var d=b.dataset;
 if(d.fl){fl=d.fl;pick=null;}
 else if(d.tog){var l=L(d.tog);l[3]=l[3]?0:1;scene='';}
 else if(d.all){var f=d.all,on=cnt(f)>0;F[f].L.forEach(function(l){l[3]=on?0:1;});scene='';pick=null;}
 else if(d.pick){pick=(d.pick==='x'||pick===d.pick)?null:d.pick;if(pick){var l2=L(pick);l2[3]=1;}}
 else if(d.col){var q=d.col.split(':'),l3=L(q[0]+':'+q[1]);l3[5]=q[2];l3[3]=1;scene='';}
 else if(d.sc){scn(d.sc);return;}
 render();});
el.addEventListener('input',function(e){var d=e.target.dataset;if(!d.dim)return;var l=L(d.dim);l[4]=+e.target.value;l[3]=1;scene='';
 var sp=e.target.nextElementSibling;if(sp)sp.textContent=l[4]+' %';var row=e.target.closest('.rd-pk').previousElementSibling,pc=row&&row.querySelector('.rd-pc');if(pc)pc.textContent=l[4]+' %';});
render();})();
