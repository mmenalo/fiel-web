/* Graf temperature prostorije za zadnja 24 h (izmišljeni, uvjerljivi podaci).
   S = raspored [[od,do,temp],...], cur = trenutna izmjerena, seed = broj za šum, on = grijanje uključeno */
function fielGraf(S,cur,seed,on){
 var now=new Date(),nh=now.getHours()+now.getMinutes()/60,N=96,W=600,H=190,pl=34,pr=10,pt=10,pb=24;
 function tAt(h){h=((h%24)+24)%24;for(var i=0;i<S.length;i++)if(h>=S[i][0]&&h<S[i][1])return S[i][2];return S[S.length-1][2];}
 function rnd(i){var x=Math.sin(i*12.9898+seed*78.233)*43758.5453;return x-Math.floor(x);}
 var tg=[],ms=[],m=tAt(nh-24)-0.4;
 for(var i=0;i<=N;i++){var h=nh-24+i/4,t=tAt(h);tg.push(t);
  m+=(t-m)*(t>m?0.16:0.07)+(rnd(i)-.5)*0.08;ms.push(m);}
 var off=cur-ms[N];for(i=0;i<=N;i++)ms[i]+=off*i/N;
 var all=tg.concat(ms),lo=Math.floor(Math.min.apply(0,all)*2)/2-0.5,hi=Math.ceil(Math.max.apply(0,all)*2)/2+0.5;
 var X=function(i){return pl+(W-pl-pr)*i/N;},Y=function(v){return pt+(H-pt-pb)*(hi-v)/(hi-lo);};
 var g='',st=(hi-lo)>4?1:0.5;for(var v=Math.ceil(lo/st)*st;v<=hi;v+=st)g+='<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+Y(v)+'" y2="'+Y(v)+'" stroke="rgba(255,255,255,.08)"/><text x="'+(pl-6)+'" y="'+(Y(v)+3)+'" text-anchor="end">'+String(v).replace('.',',')+'°</text>';
 for(i=0;i<=N;i+=24){var hr=Math.round(((nh-24+i/4)%24+24)%24*4)/4;g+='<text x="'+X(i)+'" y="'+(H-6)+'" text-anchor="middle">'+(i===N?'sada':('0'+Math.floor(hr)).slice(-2)+':'+('0'+Math.round((hr%1)*60)).slice(-2))+'</text>';}
 var pt2='',pm='';for(i=0;i<=N;i++){pt2+=(i?'H':'M')+X(i).toFixed(1)+(i?'':','+Y(tg[0]).toFixed(1));if(i<N&&tg[i+1]!==tg[i])pt2+='V'+Y(tg[i+1]).toFixed(1);pm+=(i?'L':'M')+X(i).toFixed(1)+','+Y(ms[i]).toFixed(1);}
 var area=pm+'L'+X(N)+','+(H-pb)+'L'+X(0)+','+(H-pb)+'Z';
 var mn=Math.min.apply(0,ms),mx=Math.max.apply(0,ms);
 return '<svg viewBox="0 0 '+W+' '+H+'" class="fg-svg" role="img" aria-label="Temperatura zadnja 24 sata"><defs><linearGradient id="fgA'+seed+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f59e0b" stop-opacity=".35"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></linearGradient></defs>'+g+
  '<path d="'+area+'" fill="url(#fgA'+seed+')"/><path d="'+pt2+'" fill="none" stroke="#8b7cf6" stroke-width="2" stroke-dasharray="5 4"/><path d="'+pm+'" fill="none" stroke="#f59e0b" stroke-width="2.2" stroke-linejoin="round"/><circle cx="'+X(N)+'" cy="'+Y(ms[N])+'" r="4" fill="#f59e0b"/></svg>'+
  '<div class="fg-leg"><span><i style="background:#f59e0b"></i>Izmjereno</span><span><i class="d"></i>Cilj po rasporedu</span><span>Najniže '+mn.toFixed(1).replace('.',',')+' °C · najviše '+mx.toFixed(1).replace('.',',')+' °C</span></div>';
}
