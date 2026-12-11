(function(){try{var b=document.body.innerText||"";var rs=Array.from(document.querySelectorAll("input[type=radio],input[type=checkbox]")).map(function(r){return (r.name||r.id||"?")+"="+r.checked;}).join(",");
var inv=Array.from(document.querySelectorAll("[aria-invalid=true]")).map(function(e){return e.tagName+(e.id||e.name||"");}).join(",");
return b.slice(-1300).replace(/\n+/g," / ")+"\nRADIOS "+rs+"\nINVALID "+inv;}catch(e){return "ERR "+e;}})()
