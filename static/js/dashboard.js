// KinoFond Dashboard JS

function toggleSidebar() {
  const sidebar = document.querySelector('.dash-sidebar');
  if (sidebar) sidebar.classList.toggle('open');
}

document.addEventListener('DOMContentLoaded', function() {
  // Highlight current nav link
  const path = window.location.pathname;
  document.querySelectorAll('.dash-nav-link').forEach(link => {
    if (link.getAttribute('href') === path) link.classList.add('active');
  });

  // Auto-dismiss alerts
  setTimeout(() => {
    document.querySelectorAll('.dash-alert').forEach(el => {
      el.style.transition = 'opacity 0.5s';
      el.style.opacity = '0';
      setTimeout(() => el.remove(), 500);
    });
  }, 4000);

  // Slug auto-generate from name in genre form
  const nameInput = document.querySelector('input[name="name"]');
  const slugInput = document.querySelector('input[name="slug"]');
  if (nameInput && slugInput) {
    nameInput.addEventListener('input', () => {
      slugInput.value = nameInput.value.toLowerCase()
        .replace(/\s+/g, '-').replace(/[^a-z0-9-]/g, '');
    });
  }
});
