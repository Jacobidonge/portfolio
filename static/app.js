(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduit = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');

  /* ---------- Menu hamburger ---------- */
  const menu = $('#menu'), burger = $('#burger');
  const ouvrir = (v) => {
    menu.classList.toggle('open', v);
    burger.setAttribute('aria-expanded', v);
    burger.setAttribute('aria-label', v ? burger.dataset.close : burger.dataset.open);
    document.body.style.overflow = v && innerWidth <= 900 ? 'hidden' : '';
  };
  burger.addEventListener('click', () => ouvrir(!menu.classList.contains('open')));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) ouvrir(false); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape') ouvrir(false); });
  addEventListener('resize', () => { if (innerWidth > 900) ouvrir(false); });

  /* ---------- Mode clair / sombre ---------- */
  const racine = document.documentElement, meta = $('meta[name=theme-color]');
  const appliquer = (t) => {
    racine.dataset.theme = t;
    if (meta) meta.content = t === 'dark' ? '#150b1d' : '#fbf4ea';
  };
  appliquer(racine.dataset.theme);
  $('#theme').addEventListener('click', () => {
    const t = racine.dataset.theme === 'dark' ? 'light' : 'dark';
    if (document.startViewTransition && !reduit) document.startViewTransition(() => appliquer(t));
    else appliquer(t);
    try { localStorage.setItem('theme', t); } catch (e) {}
  });

  /* ---------- Défilement fluide, barre de progression, soleil qui descend ---------- */
  $$('a[href^="#"]').forEach((a) => a.addEventListener('click', (e) => {
    const id = a.getAttribute('href');
    const cible = id.length > 1 ? $(id) : null;
    if (!cible) return;
    e.preventDefault();
    const y = id === '#accueil' ? 0 : cible.getBoundingClientRect().top + scrollY - 64;
    scrollTo({ top: Math.max(0, y), behavior: reduit ? 'auto' : 'smooth' });
    history.replaceState(null, '', id);
  }));
  const barre = $('#progress'), entete = $('#top'), soleil = $('#sunwrap'), hero = $('#accueil');
  let attente = false;
  const surScroll = () => {
    attente = false;
    const h = document.documentElement.scrollHeight - innerHeight;
    barre.style.width = (h > 0 ? (scrollY / h) * 100 : 0) + '%';
    entete.classList.toggle('scrolled', scrollY > 10);
    if (soleil && !reduit) soleil.style.setProperty('--p', Math.min(1, scrollY / hero.offsetHeight).toFixed(3));
  };
  addEventListener('scroll', () => { if (!attente) { attente = true; requestAnimationFrame(surScroll); } }, { passive: true });
  surScroll();

  /* ---------- Lien actif ---------- */
  const liens = $$('#menu a');
  const spy = new IntersectionObserver((es) => es.forEach((en) => {
    if (en.isIntersecting) liens.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === '#' + en.target.id));
  }), { rootMargin: '-45% 0px -50% 0px' });
  liens.map((a) => $(a.getAttribute('href'))).filter(Boolean).forEach((s) => spy.observe(s));

  /* ---------- Apparition ---------- */
  const rev = $$('.reveal');
  rev.forEach((el, i) => el.style.setProperty('--d', (i % 3) * 0.07 + 's'));
  if ('IntersectionObserver' in window && !reduit) {
    const io = new IntersectionObserver((es) => es.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { threshold: 0.1, rootMargin: '0px 0px -5% 0px' });
    rev.forEach((el) => io.observe(el));
  } else rev.forEach((el) => el.classList.add('in'));

  /* ---------- Halo des cartes qui suit le curseur ---------- */
  $$('.card').forEach((el) => el.addEventListener('pointermove', (e) => {
    const r = el.getBoundingClientRect();
    el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
    el.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }));

  /* ---------- Filtre des compétences ---------- */
  const filtres = $$('.filt'), cartes = $$('#skills .skill');
  filtres.forEach((b) => b.addEventListener('click', () => {
    filtres.forEach((x) => x.setAttribute('aria-pressed', x === b));
    cartes.forEach((c, i) => {
      const ok = b.dataset.f === 'all' || c.dataset.cat === b.dataset.f;
      c.hidden = !ok;
      c.classList.remove('pop');
      if (ok) { c.classList.add('in'); void c.offsetWidth; c.style.animationDelay = (i * 0.04) + 's'; c.classList.add('pop'); }
    });
  }));

  /* ---------- Heure de Kinshasa ---------- */
  const horloge = $('#clock');
  if (horloge) {
    const fmt = new Intl.DateTimeFormat('fr-FR', { hour: '2-digit', minute: '2-digit', timeZone: 'Africa/Kinshasa' });
    const maj = () => (horloge.textContent = fmt.format(new Date()));
    maj(); setInterval(maj, 20000);
  }

  /* ---------- Le soleil suit légèrement la souris ---------- */
  if (soleil && !reduit && matchMedia('(pointer:fine)').matches) {
    hero.addEventListener('pointermove', (e) => {
      soleil.style.setProperty('--px', ((e.clientX / innerWidth) - 0.5).toFixed(3));
      soleil.style.setProperty('--py', ((e.clientY / innerHeight) - 0.5).toFixed(3));
    });
  }

  /* ---------- Copier l'e-mail ---------- */
  const copie = $('#copy');
  if (copie) copie.addEventListener('click', async () => {
    const lab = $('span', copie), ancien = lab.textContent;
    try { await navigator.clipboard.writeText(copie.dataset.copy); lab.textContent = copie.dataset.done; }
    catch (e) { lab.textContent = copie.dataset.copy; }
    setTimeout(() => (lab.textContent = ancien), 2200);
  });

  /* ---------- Formulaire : e-mail réel (Web3Forms) ou repli WhatsApp / messagerie ---------- */
  const form = $('#form'), hint = $('#hint');
  let canal = 'mail';
  const dire = (txt, cls = '') => { hint.textContent = txt; hint.className = 'hint ' + cls; };
  $$('button[type=submit]', form).forEach((b) => b.addEventListener('click', () => (canal = b.dataset.canal)));
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const d = new FormData(form), g = (n) => (d.get(n) || '').toString().trim();
    const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(g('email'));
    const manque = { nom: !g('nom'), message: !g('message'), email: canal === 'mail' && !emailOk };
    Object.entries(manque).forEach(([n, v]) => form.elements[n].classList.toggle('err', v));
    if (Object.values(manque).some(Boolean)) return dire(form.dataset.err, 'bad');
    if (d.get('botcheck')) return;
    const intro = form.dataset.waintro.replace('{nom}', g('nom')).replace('{type}', g('type'));
    const texte = `${intro}\n\n${g('message')}`;

    if (canal === 'wa') {
      dire(form.dataset.waopen);
      return void window.open(`https://wa.me/${form.dataset.wa}?text=${encodeURIComponent(texte)}`, '_blank', 'noopener');
    }
    if (!form.dataset.key) {   // pas de clé configurée : on ouvre la messagerie du visiteur
      dire(form.dataset.mailopen);
      return void (location.href = `mailto:${form.dataset.mail}?subject=${encodeURIComponent(g('type') + ' : ' + g('nom'))}&body=${encodeURIComponent(texte + '\n\n' + g('email'))}`);
    }
    const bouton = $('button[data-canal=mail]', form);
    bouton.disabled = true; dire(form.dataset.sending);
    try {
      const r = await fetch('https://api.web3forms.com/submit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ access_key: form.dataset.key, subject: `Portfolio : ${g('type')} (${g('nom')})`,
          from_name: g('nom'), name: g('nom'), email: g('email'), message: texte, replyto: g('email') }),
      });
      const j = await r.json();
      if (!r.ok || !j.success) throw new Error(j.message || r.status);
      form.reset(); dire(form.dataset.ok, 'ok');
    } catch (err) { dire(form.dataset.fail, 'bad'); }
    finally { bouton.disabled = false; }
  });
})();