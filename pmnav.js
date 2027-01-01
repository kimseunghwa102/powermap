/* 파워맵 하위 페이지 공통 위쪽 메뉴: 어느 페이지에서든 같은 곳으로 이동 */
(function(){
 var L='ko';try{L=new URLSearchParams(location.search).get('lang')||localStorage.getItem('pm-lang')||'ko'}catch(e){}
 var W={ko:['지구본','관계도','기업관계','포럼·인물','역사 사료','와우뉴스'],en:['Globe','Network','Companies','Forums','History','WOW News'],vi:['Địa cầu','Sơ đồ','Doanh nghiệp','Diễn đàn','Lịch sử','WOW News'],es:['Globo','Red','Empresas','Foros','Historia','WOW News'],zh:['地球仪','关系图','企业关系','论坛','历史','WOW新闻'],ja:['地球儀','関係図','企業関係','フォーラム','歴史資料','WOWニュース'],id:['Globe','Jaringan','Perusahaan','Forum','Sejarah','WOW News']}[L]||null;
 var w=W||['Globe','Network','Companies','Forums','History','WOW News'];
 var P=[['./index.html#home','idx'],['./index.html#map','map'],['./corp.html','corp'],['./network.html','network'],['./historical-societies.html','historical-societies']];
 var here=(location.pathname.split('/').pop()||'').replace('.html','');if(here==='forums')here='network';
 var css='#pmnav{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:4px;overflow-x:auto;scrollbar-width:none;padding:6px 12px;background:#020a07f2;border-bottom:1px solid #1d3a30;font:600 13px system-ui,-apple-system,"Noto Sans KR",sans-serif;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}#pmnav::-webkit-scrollbar{display:none}#pmnav a{flex:none;color:#9fd8bf;text-decoration:none;padding:7px 11px;border-radius:8px;white-space:nowrap}#pmnav a:hover,#pmnav a:focus-visible{background:#0f2a21;color:#eafff3}#pmnav a.on{background:#123a2e;color:#8ff3c4}#pmnav .b{color:#eafff3;font-weight:800;margin-right:6px}#pmnav .b i{display:inline-block;width:10px;height:10px;border:2px solid #38f2a0;border-radius:2px;margin-right:6px;vertical-align:-1px}';
 var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
 var n=document.createElement('nav');n.id='pmnav';n.setAttribute('aria-label',L==='ko'?'파워맵 메뉴':'PowerMap menu');
 n.innerHTML='<a class="b" href="./index.html#home"><i></i>'+(L==='ko'?'파워맵':'PowerMap')+'</a>'+P.map(function(p,i){return '<a href="'+p[0]+'"'+(p[1]===here?' class="on" aria-current="page"':'')+'>'+w[i]+'</a>'}).join('')+'<a href="https://kimseunghwa102.github.io/wownews/" target="_top">'+w[5]+'</a>';
 document.body.insertBefore(n,document.body.firstChild);
})();
