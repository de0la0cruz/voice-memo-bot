(() => {
 const dialogs=[...document.querySelectorAll('tp-yt-paper-dialog,ytcp-dialog,[role=dialog]')].filter(e=>e.getClientRects().length && e.innerText.includes('Video published') && e.innerText.includes(__MEMO_TITLE__));
 const ids=new Set(dialogs.flatMap(e=>[...e.querySelectorAll('a[href]')].map(a=>a.href.split('?')[0]).filter(u=>/^https:\/\/(?:www\.)?youtube\.com\/shorts\/[A-Za-z0-9_-]{11}$|^https:\/\/youtu\.be\/[A-Za-z0-9_-]{11}$/.test(u))));
 return ids.size===1 ? [...ids][0] : 'No unique published link';
})()