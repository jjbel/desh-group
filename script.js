// Publication filter. Without JavaScript the full list is shown.
const box = document.querySelector('.filters');
box.hidden = false;
box.addEventListener('click', e => {
  const b = e.target.closest('button');
  if (!b) return;
  for (const x of box.children) x.setAttribute('aria-pressed', x === b);
  for (const y of document.querySelectorAll('.year')) {
    let any = false;
    for (const li of y.querySelectorAll('li')) {
      li.hidden = b.dataset.show !== 'all' && li.dataset.at !== b.dataset.show;
      any ||= !li.hidden;
    }
    y.hidden = !any;
  }
});
// Theme preview: ?theme=1 to ?theme=5. Remove this block once one is chosen.
const t = new URLSearchParams(location.search).get('theme');
if (/^[1-5]$/.test(t)) {
  const l = document.createElement('link');
  l.rel = 'stylesheet';
  l.href = `themes/${t}.css`;
  document.head.append(l);
  const n = document.createElement('nav');
  n.style.cssText = 'position:fixed;right:8px;bottom:8px;z-index:9;background:#fff;border:1px solid #888;padding:4px 10px;font:15px system-ui';
  n.innerHTML = 'Theme ' + [1, 2, 3, 4, 5].map(i => i == t ? `<b style="padding:8px">${i}</b>` : `<a style="padding:8px" href="?theme=${i}">${i}</a>`).join('');
  document.body.append(n);
}
