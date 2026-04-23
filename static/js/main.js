// KinoFond — Main JS

function toggleNav() {
  const links = document.querySelector('.nav-links');
  if (links) links.style.display = links.style.display === 'flex' ? 'none' : 'flex';
}

// Star rating hover
document.addEventListener('DOMContentLoaded', function() {
  const picker = document.getElementById('star-picker');
  if (picker) {
    const stars = picker.querySelectorAll('.star');
    stars.forEach((star, idx) => {
      star.addEventListener('mouseenter', () => {
        stars.forEach((s, i) => s.classList.toggle('active', i <= idx));
      });
    });
    picker.addEventListener('mouseleave', () => {
      const val = parseInt(document.getElementById('rating-input')?.value || 0);
      stars.forEach((s, i) => s.classList.toggle('active', i < val));
    });
  }

  // Auto-dismiss messages
  setTimeout(() => {
    document.querySelectorAll('.alert').forEach(el => {
      el.style.transition = 'opacity 0.5s';
      el.style.opacity = '0';
      setTimeout(() => el.remove(), 500);
    });
  }, 4000);
});
