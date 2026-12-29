window.Faces=(()=>{
 let db={photos:{},sources:{},local:{}};
 const escape=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
 const get=id=>db.photos[id]?.[0];
 function face(id,name,size=38){
  const words=name.trim().split(/\s+/),ini=words.length>1?words[0][0]+words.at(-1)[0]:name.slice(0,2);
  const url=get(id);
  return '<span class="pic" aria-hidden="true" style="width:'+size+'px;height:'+size+'px;font-size:'+Math.round(size*.35)+'px">'+escape(ini.toUpperCase())+(url?'<img loading="lazy" decoding="async" referrerpolicy="no-referrer" src="'+escape(url)+'" alt="">':'')+'</span>'
 }
 function credit(id,p){
  const img=db.photos[id];if(!img)return '<small>사진 미확인</small>';
  const src=p.credit?.[1]||db.sources[img[1]];
  return src?'<a href="'+escape(src)+'" target="_blank" rel="noopener noreferrer">'+escape(p.credit?.[0]||'사진 출처')+' ↗</a>':''
 }
 document.addEventListener('error',ev=>{if(ev.target?.matches?.('.pic img'))ev.target.remove()},true);
 const ready=fetch('./data/world/portraits.json?v=14').then(r=>r.json()).then(x=>{db=x}).catch(()=>{});
 function regional(cc,id){let a=db.photos[db.local[cc==='world'?id:cc+'_'+id]];return a&&db.sources[a[1]]?{file:a[0],url:db.sources[a[1]],credit:'공식 프로필 ↗'}:null}
 return {ready,get,face,credit,escape,regional}
})();
