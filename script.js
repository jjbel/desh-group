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
