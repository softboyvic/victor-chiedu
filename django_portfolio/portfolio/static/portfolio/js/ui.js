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

/* ============ Contact form (front-end demo submit) ============ */
(function(){
  const form = document.getElementById('contact-form');
  const status = document.getElementById('form-status');
  form.addEventListener('submit', function(e){
    e.preventDefault();
    // In the Django version this posts to /contact/ with a real view + CSRF token.
    status.textContent = 'Message captured — wire this form to your Django /contact/ view to send it.';
    setTimeout(()=>{ status.textContent=''; }, 5000);
  });
})();
