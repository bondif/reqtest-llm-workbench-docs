(() => {
  const input = document.getElementById('site-search');
  const panel = document.getElementById('search-results');
  if (!input || !panel) return;
  let index = null;
  const escape = text => String(text).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  input.addEventListener('input', async () => {
    const query = input.value.trim().toLowerCase();
    if (query.length < 2) { panel.hidden = true; panel.innerHTML = ''; return; }
    if (!index) {
      try { index = await (await fetch('search-index.json')).json(); }
      catch (_) { panel.hidden = false; panel.textContent = 'Search index unavailable.'; return; }
    }
    const terms = query.split(/\s+/);
    const matches = index.map(item => ({item, haystack: `${item.title} ${item.summary} ${item.text}`.toLowerCase(),
      score: terms.reduce((n,t) => n + (item.title.toLowerCase().includes(t) ? 5 : 0) + (item.summary.toLowerCase().includes(t) ? 2 : 0) + (item.text.toLowerCase().includes(t) ? 1 : 0), 0)}))
      .filter(x => terms.every(t => x.haystack.includes(t))).sort((a,b) => b.score - a.score).slice(0, 7);
    panel.innerHTML = matches.length ? matches.map(({item}) => `<a href="${escape(item.url)}"><strong>${escape(item.title)}</strong><small>${escape(item.summary)}</small></a>`).join('') : '<small>No matching chapters.</small>';
    panel.hidden = false;
  });
  input.addEventListener('keydown', e => {
    if (e.key === 'Escape') { input.value = ''; panel.hidden = true; panel.innerHTML = ''; }
  });
})();
