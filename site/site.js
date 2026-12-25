// The side panel takes the colours of the project in the middle of the screen.
const side = document.getElementById('side');
const seen = new IntersectionObserver(entries => {
  for (const { target, isIntersecting } of entries) {
    const link = side.querySelector(`a[href="#${target.id}"]`);
    if (!isIntersecting) { link?.removeAttribute('aria-current'); continue; }
    link?.setAttribute('aria-current', 'true');
    side.style.setProperty('--side-bg', target.style.getPropertyValue('--bg'));
    side.style.setProperty('--side-ink', target.style.getPropertyValue('--ink'));
  }
}, { rootMargin: '-50% 0px -50% 0px' });
document.querySelectorAll('.band, .small, .about').forEach(band => seen.observe(band));
