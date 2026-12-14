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
    burger.setAttribute('aria-label', v ? 'Fermer le menu' : 'Ouvrir le menu');
    document.body.style.overflow = v && innerWidth <= 880 ? 'hidden' : '';
  };
  burger.addEventListener('click', () => ouvrir(!menu.classList.contains('open')));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) ouvrir(false); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape') ouvrir(false); });
  addEventListener('resize', () => { if (innerWidth > 880) ouvrir(false); });

  /* ---------- Mode clair / sombre ---------- */
  const racine = document.documentElement, meta = $('meta[name=theme-color]');
  const appliquer = (t) => {
    racine.dataset.theme = t;
    if (meta) meta.content = t === 'dark' ? '#1a0f2e' : '#fff7ef';
  };
  appliquer(racine.dataset.theme);
  $('#theme').addEventListener('click', () => {
    const t = racine.dataset.theme === 'dark' ? 'light' : 'dark';
    appliquer(t);
    try { localStorage.setItem('theme', t); } catch (e) {}
  });

  /* ---------- Défilement fluide (fallback JS) + barre de progression ---------- */
  $$('a[href^="#"]').forEach((a) => a.addEventListener('click', (e) => {
    const cible = $(a.getAttribute('href'));
    if (!cible) return;
    e.preventDefault();
    const y = cible.getBoundingClientRect().top + scrollY - (a.getAttribute('href') === '#accueil' ? 0 : 66);
    scrollTo({ top: Math.max(0, y), behavior: reduit ? 'auto' : 'smooth' });
    history.replaceState(null, '', a.getAttribute('href'));
  }));
  const barre = $('#progress'), entete = $('#top');
  const surScroll = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    barre.style.width = (h > 0 ? (scrollY / h) * 100 : 0) + '%';
    entete.classList.toggle('scrolled', scrollY > 10);
  };
  addEventListener('scroll', surScroll, { passive: true });
  surScroll();

  /* ---------- Lien actif dans le menu ---------- */
  const liens = $$('#menu a');
  const sections = liens.map((a) => $(a.getAttribute('href'))).filter(Boolean);
  const spy = new IntersectionObserver((es) => es.forEach((en) => {
    if (en.isIntersecting) liens.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === '#' + en.target.id));
  }), { rootMargin: '-45% 0px -50% 0px' });
  sections.forEach((s) => spy.observe(s));

  /* ---------- Apparition au défilement ---------- */
  const rev = $$('.reveal');
  rev.forEach((el, i) => { el.style.setProperty('--d', (i % 4) * 0.08 + 's'); });
  if ('IntersectionObserver' in window && !reduit) {
    const io = new IntersectionObserver((es) => es.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    rev.forEach((el) => io.observe(el));
  } else rev.forEach((el) => el.classList.add('in'));

  /* ---------- Machine à écrire ---------- */
  const typed = $('#typed');
  if (typed && !reduit) {
    let roles = [];
    try { roles = JSON.parse(typed.dataset.roles); } catch (e) {}
    let r = 0, k = roles.length ? roles[0].length : 0, effacer = true;
    const pas = () => {
      const mot = roles[r];
      typed.textContent = mot.slice(0, k);
      let delai = effacer ? 38 : 70;
      if (effacer) { k--; if (k < 0) { effacer = false; k = 0; r = (r + 1) % roles.length; delai = 300; } }
      else { k++; if (k > mot.length) { effacer = true; k = mot.length; delai = 1800; } }
      setTimeout(pas, delai);
    };
    if (roles.length > 1) setTimeout(() => { effacer = true; pas(); }, 2200);
  }

  /* ---------- Copier l'e-mail ---------- */
  const copie = $('#copy');
  if (copie) copie.addEventListener('click', async () => {
    const lab = $('span', copie), ancien = lab.textContent;
    try { await navigator.clipboard.writeText(copie.dataset.copy); lab.textContent = 'Copié !'; }
    catch (e) { lab.textContent = copie.dataset.copy; }
    setTimeout(() => (lab.textContent = ancien), 2000);
  });

  /* ---------- Formulaire : WhatsApp ou e-mail ---------- */
  const form = $('#form'), hint = $('#hint');
  let canal = 'wa';
  $$('button[type=submit]', form).forEach((b) => b.addEventListener('click', () => (canal = b.dataset.canal)));
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = new FormData(form);
    const nom = (d.get('nom') || '').trim(), msg = (d.get('message') || '').trim();
    ['nom', 'message'].forEach((n) => form.elements[n].classList.toggle('err', !(d.get(n) || '').trim()));
    if (!nom || !msg) { hint.textContent = 'Merci de renseigner votre nom et votre message.'; return; }
    const texte = `Bonjour Jacob, je suis ${nom}. Projet : ${d.get('type')}.\n\n${msg}`;
    hint.textContent = canal === 'wa' ? 'Ouverture de WhatsApp…' : 'Ouverture de votre messagerie…';
    if (canal === 'wa') window.open(`https://wa.me/${form.dataset.wa}?text=${encodeURIComponent(texte)}`, '_blank', 'noopener');
    else location.href = `mailto:${form.dataset.mail}?subject=${encodeURIComponent('Projet : ' + d.get('type'))}&body=${encodeURIComponent(texte)}`;
  });
})();
