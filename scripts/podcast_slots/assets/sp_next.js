(function(){var b=Array.from(document.querySelectorAll('button')).filter(x=>(x.innerText||'').trim()==='Next').pop();if(!b)return 'no next';b.click();return 'clicked next disabled='+b.disabled;})()
