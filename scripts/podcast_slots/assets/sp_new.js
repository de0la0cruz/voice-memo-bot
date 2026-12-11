(function(){var b=Array.from(document.querySelectorAll('a,button')).find(x=>(x.innerText||'').trim()==='New episode');if(!b)return 'no btn';b.click();return 'clicked '+b.tagName+' '+(b.href||'');})()
