// ======================================
// SpendSense AI — main.js
// ======================================

// Smooth appear animation for hero elements
document.addEventListener('DOMContentLoaded', () => {

  // -- Landing page: animate elements on load --
  const animEls = document.querySelectorAll(
    '.hero-badge, .hero-title, .hero-sub, .hero-cta, .hero-trust, .hero-visual'
  );
  animEls.forEach((el, i) => {
    el.style.opacity    = '0';
    el.style.transform  = 'translateY(24px)';
    el.style.transition = 'opacity 0.55s ease, transform 0.55s ease';
    el.style.transitionDelay = `${i * 0.1}s`;
    setTimeout(() => {
      el.style.opacity   = '1';
      el.style.transform = 'translateY(0)';
    }, 80);
  });

  // -- Feature cards staggered reveal on scroll --
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.style.opacity   = '1';
        e.target.style.transform = 'translateY(0)';
        observer.unobserve(e.target);
      }
    });
  }, { threshold: 0.15 });

  document.querySelectorAll('.feature-card').forEach((card, i) => {
    card.style.opacity    = '0';
    card.style.transform  = 'translateY(30px)';
    card.style.transition = `opacity 0.5s ease ${i * 0.08}s, transform 0.5s ease ${i * 0.08}s`;
    observer.observe(card);
  });

  // -- Password strength meter (signup page) --
  const pwInput    = document.getElementById('password');
  const pwStrength = document.getElementById('pw-strength');
  if (pwInput && pwStrength) {
    pwInput.addEventListener('input', () => {
      const val = pwInput.value;
      let score = 0;
      if (val.length >= 8)             score++;
      if (/[A-Z]/.test(val))           score++;
      if (/[0-9]/.test(val))           score++;
      if (/[^A-Za-z0-9]/.test(val))    score++;

      const colors = ['#ffb3c1', '#ffd6a5', '#b5ead7', '#2d9e75'];
      const widths = ['25%', '50%', '75%', '100%'];
      pwStrength.style.background = colors[score - 1] || '#e0e0e0';
      pwStrength.style.width      = score > 0 ? widths[score - 1] : '0%';
    });
  }

  // -- Confirm password match (signup page) --
  const confirmInput = document.getElementById('confirm');
  if (confirmInput && pwInput) {
    confirmInput.addEventListener('input', () => {
      if (confirmInput.value && confirmInput.value !== pwInput.value) {
        confirmInput.style.borderColor = '#ffb3c1';
      } else {
        confirmInput.style.borderColor = '';
      }
    });
  }

  // -- Close modal on overlay click --
  const modal = document.getElementById('add-modal');
  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) modal.style.display = 'none';
    });
  }

  // -- Set today as default date in expense form --
  const dateInput = document.querySelector('input[type="date"]');
  if (dateInput && !dateInput.value) {
    dateInput.value = new Date().toISOString().split('T')[0];
  }
});