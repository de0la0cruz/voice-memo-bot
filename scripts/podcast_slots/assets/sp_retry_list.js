(() => {
 const root=document.body.innerText||'';
 const b=[...document.querySelectorAll('button')].filter(e=>e.innerText.trim()==='Retry'&&e.getClientRects().length);
 if(!location.pathname.endsWith('/show/0B5nj9Hxzdt25swEY6RskV/episodes')||!root.includes('Unable to load details')||b.length!==1)return 'No show-list retry needed';
 b[0].click();return 'Retried the show episode list';
})()
