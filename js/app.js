// AgroSensa - JavaScript de la landing

document.addEventListener('DOMContentLoaded', () => {
  // Mostrar versión desplegada en el footer
  const versionBadge = document.getElementById('version-badge');
  if (versionBadge) {
    // Esta versión se inyecta desde el pipeline de CI/CD
    const version = window.__DEPLOY_VERSION__ || 'v1.0.0';
    versionBadge.textContent = version;
  }

  // Manejo del formulario de contacto
  const form = document.querySelector('.contact-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const btn = form.querySelector('.btn');
      const originalText = btn.textContent;
      btn.textContent = 'Enviando...';
      btn.disabled = true;

      setTimeout(() => {
        alert('Mensaje enviado correctamente. Nos contactaremos a la brevedad.');
        btn.textContent = originalText;
        btn.disabled = false;
        form.reset();
      }, 1500);
    });
  }

  // Animación simple al hacer scroll en las tarjetas de servicios
  const observerOptions = { threshold: 0.2 };
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
      }
    });
  }, observerOptions);

  document.querySelectorAll('.service-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    card.style.transition = 'all 0.6s ease-out';
    observer.observe(card);
  });
});
