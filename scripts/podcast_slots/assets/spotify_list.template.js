(() => {
  const body = document.body.innerText || "";
  const correctShow = location.pathname === "/pod/show/0B5nj9Hxzdt25swEY6RskV/episodes";
  const canCreate = Array.from(document.querySelectorAll("a,button")).some(el => el.innerText.trim() === "New episode");
  const episodesLoaded = document.querySelector('a[href*="/episode/"][href*="/details"]');
  if (!correctShow || !canCreate || !episodesLoaded) return "Episode list is not ready for this show";
  const exists = /\bVoice Memo __MEMO__\b|\bvm__MEMO___spotify\b/i.test(body);
  return "has=__MEMO__:" + exists + " url=" + location.href;
})()
