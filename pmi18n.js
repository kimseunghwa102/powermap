/* 파워맵 하위 페이지 본문 번역: 한국어 글자를 고른 언어로 바꿈 (data/i18n/pg_{lang}.json + pg_names.json) */
(function(){
 var L='ko';try{var q=new URLSearchParams(location.search).get('lang');if(q){localStorage.setItem('pm-lang',q)}L=q||localStorage.getItem('pm-lang')||'ko'}catch(e){}
 var LS=['en','vi','es','zh','ja','id'];if(LS.indexOf(L)<0)return;
 var de=document.documentElement;de.lang=L;de.classList.add('pmi-wait');
 var st=document.createElement('style');st.textContent='html.pmi-wait body{visibility:hidden}html:not([lang=ko]) .record p.en{display:none}';(document.head||de).appendChild(st);
 var show=function(){de.classList.remove('pmi-wait')};var to=setTimeout(show,2500);
 var U={people:{en:'$1 people',vi:'$1 người',es:'$1 personas',zh:'$1人',ja:'$1人',id:'$1 orang'},groups:{en:'$1 groups',vi:'$1 nhóm',es:'$1 grupos',zh:'$1个对象',ja:'$1団体',id:'$1 kelompok'},recs:{en:'$1 records',vi:'$1 hồ sơ',es:'$1 registros',zh:'$1条',ja:'$1件',id:'$1 catatan'},
  sh:{en:'shared by $1+',vi:'chung ở $1+ nhóm',es:'en común en $1+',zh:'$1个以上共同',ja:'$1団体以上共通',id:'sama di $1+'},see:{en:'Show $1+',vi:'Xem $1+',es:'Ver $1+',zh:'查看$1个以上',ja:'$1団体以上を表示',id:'Lihat $1+'},plus:{en:'$1+ groups',vi:'$1+ nhóm',es:'$1+ grupos',zh:'$1个以上',ja:'$1団体以上',id:'$1+ kelompok'},
  rest:{en:'Show $1 more',vi:'Xem thêm $1',es:'Ver $1 más',zh:'查看其余$1个',ja:'残り$1団体を表示',id:'Lihat $1 lagi'},src:{en:'$1 more sources',vi:'Thêm $1 nguồn',es:'$1 fuentes más',zh:'另有$1个出处',ja:'出典をあと$1件表示',id:'$1 sumber lagi'},more:{en:' +$1 more',vi:' +$1',es:' +$1 más',zh:' 等另$1个',ja:' 他$1件',id:' +$1 lagi'},
  yr:{en:'$1',vi:'$1',es:'$1',zh:'$1年',ja:'$1年',id:'$1'}};
 var N='(\\d[\\d,.]*)';
 var PRE=[[new RegExp(N+'\\s*곳 이상 공통','g'),'sh'],[new RegExp(N+'\\s*곳 이상 보기','g'),'see'],[new RegExp(N+'\\s*곳 이상','g'),'plus'],[new RegExp('나머지 '+N+'\\s*곳 보기','g'),'rest'],[new RegExp('출처 '+N+'\\s*개 더 보기','g'),'src'],[new RegExp(' 외 '+N+'\\s*(?:건|곳|명)','g'),'more'],[new RegExp(N+'\\s*개 기록','g'),'recs']];
 var POST=[[new RegExp(N+'\\s*명','g'),'people'],[new RegExp(N+'\\s*곳','g'),'groups'],[new RegExp(N+'\\s*건','g'),'recs'],[new RegExp(N+'\\s*개\\s?','g'),null],[/(\d{3,4})년/g,'yr'],[/\s*[가-힣][가-힣\s]*…/g,null]];
 var H=/[가-힣]/,M=null,RX=null;
 function esc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}
 var P={};
 function tr(s){if(!s||!H.test(s))return s;var t=s.trim();if(M[t]!=null)return s.replace(t,M[t]);if(/^[가-힣]{1,2}$/.test(t)&&P[t])return s.replace(t,P[t]);
  PRE.forEach(function(r){s=s.replace(r[0],U[r[1]][L])});
  if(RX)s=s.replace(RX,function(m){return M[m]});
  POST.forEach(function(r){s=s.replace(r[0],r[1]?U[r[1]][L]:(r[0].source.indexOf('…')>0?'…':'$1 '))});
  return s}
 var A=['placeholder','title','aria-label','alt'];
 function skip(el){for(var e=el;e&&e.nodeType===1;e=e.parentElement){var tg=e.tagName;if(tg==='SCRIPT'||tg==='STYLE'||tg==='TEXTAREA'||e.getAttribute('translate')==='no'||e.id==='pmnav')return true}return false}
 function el1(e){A.forEach(function(a){var v=e.getAttribute&&e.getAttribute(a);if(v&&H.test(v)){var n=tr(v);if(n!==v)e.setAttribute(a,n)}});if((e.tagName==='INPUT')&&/^(button|submit)$/i.test(e.type)&&H.test(e.value))e.value=tr(e.value)}
 function txt(n){var v=n.nodeValue;if(v&&H.test(v)&&!skip(n.parentElement)){var x=tr(v);if(x!==v)n.nodeValue=x}}
 function walk(root){if(!root)return;if(root.nodeType===3){txt(root);return}if(root.nodeType!==1||skip(root))return;el1(root);
  var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT|NodeFilter.SHOW_ELEMENT,null),n;while((n=w.nextNode())){if(n.nodeType===3)txt(n);else el1(n)}}
 var busy=false;
 function start(){walk(document.body);if(H.test(document.title))document.title=tr(document.title);clearTimeout(to);show();
  new MutationObserver(function(ms){if(busy)return;busy=true;try{ms.forEach(function(m){if(m.type==='characterData')txt(m.target);else if(m.type==='attributes')el1(m.target);else m.addedNodes.forEach(walk)})}finally{busy=false}})
   .observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:A})}
 Promise.all([fetch('data/i18n/pg_'+L+'.json').then(function(r){return r.json()}),fetch('data/i18n/pg_names.json').then(function(r){return r.json()})]).then(function(x){
  M=Object.assign({},x[1],x[0].t);var k=Object.keys(M).filter(function(s){return s.length>1&&H.test(s)}).sort(function(a,b){return b.length-a.length});
  RX=k.length?new RegExp(k.map(esc).join('|'),'g'):null;
  Object.keys(x[1]).forEach(function(n){if(/^[가-힣]{2,4}$/.test(n)){var w=String(x[1][n]).split(/[\s-]+/).filter(Boolean);var ini=(w[0]||'')[0]+((w[1]||'')[0]||'');[n.slice(0,2),n.slice(0,1)].forEach(function(p){if(!(p in P))P[p]=ini.toUpperCase()})}});
  if(document.body)start();else document.addEventListener('DOMContentLoaded',start)}).catch(show);
})();
