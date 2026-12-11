(() => {
 const text=[...document.querySelectorAll('tp-yt-paper-dialog,ytcp-dialog,[role=dialog]')].filter(x=>x.getClientRects().length).map(x=>x.innerText).join(' ');
 const warning=text.match(/daily upload limit|too many uploads|uploading has been disabled|verify (?:your identity|your phone)|temporarily restricted/i);
 if(warning)return 'warning:'+warning[0];
 return document.querySelector('input[type=file]') ? 'ready' : 'loading';
})()