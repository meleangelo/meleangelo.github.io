(() => {
  'use strict';
  const root = document.documentElement;
  const theme = document.querySelector('.theme-toggle');
  const getTheme = () => { try {return localStorage.getItem('amele-theme')} catch {return null} };
  const mode = getTheme() || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  function setTheme(v) {
    root.dataset.theme = v;
    if (theme) theme.setAttribute('aria-label',v === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
  }
  setTheme(mode);
  theme?.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    setTheme(next); try {localStorage.setItem('amele-theme',next)} catch {}
  });
  const menu = document.querySelector('.nav-toggle');
  const nav = document.querySelector('#nav');
  menu?.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded',String(open)); nav?.classList.toggle('open',open);
  });
  document.addEventListener('keydown', event => {
    if(event.key === 'Escape' && menu?.getAttribute('aria-expanded') === 'true') {menu.setAttribute('aria-expanded','false');nav?.classList.remove('open');menu.focus();}
  });
  const search = document.querySelector('#paper-search');
  if (search) {
    const status = document.querySelector('#status-filter'), topic = document.querySelector('#topic-filter'), year = document.querySelector('#year-filter');
    const rows = [...document.querySelectorAll('.publication')];
    const sections = [...document.querySelectorAll('.pub-section')];
    function filter() {
      const query = search.value.trim().toLowerCase();
      let count = 0;
      rows.forEach(row => {
        const show = (!query || (row.textContent+" "+row.dataset.author).toLowerCase().includes(query)) && (!status.value || row.dataset.status === status.value) && (!topic.value || JSON.parse(row.dataset.tags).includes(topic.value)) && (!year.value || row.dataset.year === year.value);
        row.hidden = !show; if(show) count++;
      });
      sections.forEach(section => section.hidden = ![...section.querySelectorAll('.publication')].some(row => !row.hidden));
      document.querySelector('#result-count').textContent = count + (count === 1 ? ' entry' : ' entries');
      document.querySelector('#empty-results').hidden = count !== 0;
    }
    search.addEventListener('input',filter); [status,topic,year].forEach(el=>el.addEventListener('change',filter));
    search.closest('form').addEventListener('submit', e => e.preventDefault());
    document.querySelector('#reset-filters').addEventListener('click',()=>{search.value=''; status.value='';topic.value='';year.value='';filter();search.focus()});
    filter();
  }
  const canvas = document.querySelector('.network-canvas');
  if(canvas) {
    const ctx=canvas.getContext('2d'); const w=canvas.width,h=canvas.height;
    // Fixed, synthetic graph. This is a conceptual dependency illustration, not empirical evidence.
    const nodes=[[65,125],[110,62],[109,183],[170,100],[170,195],[221,32],[224,123],[256,208],[293,67],[333,147],[390,82],[400,188],[445,121],[44,201],[47,47],[306,219],[378,32],[215,174],[148,31],[459,201],[453,45]];
    const edges=[[0,1],[0,2],[0,3],[0,13],[0,14],[1,3],[1,18],[2,3],[2,4],[2,13],[3,6],[3,5],[3,18],[3,17],[4,7],[4,17],[5,6],[5,8],[6,8],[6,9],[6,17],[7,9],[7,15],[8,9],[8,10],[8,16],[9,10],[9,11],[9,12],[9,15],[10,12],[10,16],[10,20],[11,12],[11,19],[12,19],[12,20],[17,7],[17,9],[18,5]];
    const hubs=new Set([3,6,9,12]);
    ctx.clearRect(0,0,w,h);ctx.strokeStyle='rgba(235,230,211,.28)';ctx.lineWidth=1.5;
    edges.forEach(([a,b])=>{ctx.beginPath();ctx.moveTo(...nodes[a]);ctx.lineTo(...nodes[b]);ctx.stroke()});
    nodes.forEach(([x,y],i)=>{ctx.beginPath();ctx.fillStyle=hubs.has(i)?'#e8ac80':'#d8e1bd';ctx.arc(x,y,hubs.has(i)?8:4.5,0,Math.PI*2);ctx.fill()});
  }
})();
