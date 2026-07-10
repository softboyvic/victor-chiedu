/* ============ Scroll reveal ============ */
(function(){
  const revealEls = document.querySelectorAll('.reveal, .narrative-beat');
  const io = new IntersectionObserver((entries)=>{
    entries.forEach(entry=>{
      if(entry.isIntersecting){
        entry.target.classList.add('in-view');
      }
    });
  }, { threshold: 0.2 });
  revealEls.forEach(el => io.observe(el));
})();

/* ============ Project filter ============ */
(function(){
  const buttons = document.querySelectorAll('.filter-btn');
  const items = document.querySelectorAll('.project-item');
  buttons.forEach(btn=>{
    btn.addEventListener('click', ()=>{
      buttons.forEach(b=>b.classList.remove('active'));
      btn.classList.add('active');
      const filter = btn.dataset.filter;
      items.forEach(item=>{
        if(filter === 'all' || item.dataset.cat === filter){
          item.style.display = '';
        } else {
          item.style.display = 'none';
        }
      });
    });
  });
})();

/* ============ Contact form (front-end now posts to Django view) ============ */
(function(){
  const form = document.getElementById('contact-form');
  const status = document.getElementById('form-status');
  if (!form) return;
  form.addEventListener('submit', function(){
    status.textContent = 'Submitting your message...';
  });
})();

/* ============ Navigation toggle ============ */
(function(){
  const navToggle = document.querySelector('.nav-toggle');
  const navLinks = document.querySelector('.nav-links');
  if (!navToggle || !navLinks) return;

  const closeNav = () => {
    navLinks.classList.remove('open');
    navToggle.setAttribute('aria-expanded', 'false');
  };

  navToggle.addEventListener('click', () => {
    const isOpen = navLinks.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', String(isOpen));
  });

  navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', closeNav);
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && navLinks.classList.contains('open')) {
      closeNav();
      navToggle.focus();
    }
  });
})();

/* ============ Page loader ============ */
(function(){
  const loadingScreen = document.getElementById('loading-screen');
  if (!loadingScreen) return;

  const hideLoading = () => {
    loadingScreen.classList.add('loaded');
    window.setTimeout(() => {
      loadingScreen.style.display = 'none';
    }, 500);
  };

  window.addEventListener('load', hideLoading);
  window.setTimeout(hideLoading, 3000);
})();
