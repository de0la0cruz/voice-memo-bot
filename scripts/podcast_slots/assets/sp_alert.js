(function(){try{var a=Array.from(document.querySelectorAll('[role=alert],[aria-live],[class*=rror],[class*=nvalid]')).map(function(e){return e.tagName+'.'+String(e.className).slice(0,40)+': '+(e.innerText||'').slice(0,150);}).filter(function(s){return s.split(': ')[1];});
var f=document.getElementById('details-form');var fd=f?Array.from(new FormData(f).entries()).map(function(p){return p[0]+'='+String(p[1]).slice(0,40);}).join(' | '):'noform';
return a.join('\n')+'\nFORM '+fd+'\nvalid='+(f&&f.checkValidity());}catch(e){return 'ERR '+e;}})()
