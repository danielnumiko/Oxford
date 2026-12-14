/* Vertical geometry of the landmarks a page and its live counterpart share.
   Reports each landmark's top, height and left edge, so the gap from one to
   the next can be compared between live and ours. */
(function(){
  var MARKS = ["DPhil in Biology","A postgraduate research degree","Full time",
    "Part time","Upcoming application deadline","Expected length",
    "Show contents","About the course","Biology at Oxford",
    "The Life and Mind Building"];
  function norm(s){return (s||'').replace(/\s+/g,' ').trim();}
  var out=[], seen={};
  MARKS.forEach(function(m){
    var hit=null;
    var all=document.querySelectorAll('h1,h2,h3,h4,p,span,div,dt,dd,a,nav,section,figcaption');
    for(var i=0;i<all.length;i++){
      var e=all[i], t=norm(e.textContent);
      if(t.indexOf(m)!==0) continue;
      var s=getComputedStyle(e), b=e.getBoundingClientRect();
      if(s.display==='none'||s.visibility==='hidden'||b.height===0) continue;
      if(t.length>m.length+260) continue;      /* a wrapper, not the thing */
      if(!hit||b.height<hit.h){
        hit={mark:m,tag:e.tagName,top:Math.round(b.top+scrollY),
             h:Math.round(b.height),left:Math.round(b.left),
             w:Math.round(b.width)};
      }
    }
    if(hit&&!seen[m]){seen[m]=1;out.push(hit);}
  });
  out.sort(function(a,b){return a.top-b.top;});
  for(var i=1;i<out.length;i++){
    out[i].gapFromPrev = out[i].top - (out[i-1].top + out[i-1].h);
  }
  return out;
})()
