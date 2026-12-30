// Text comes in as it is reached, and the finch flies once. Without this file everything is simply there.
const seen = new IntersectionObserver((entries) => {
  for (const entry of entries) {
    if (!entry.isIntersecting) continue;
    entry.target.classList.add('in');
    seen.unobserve(entry.target);
  }
}, { threshold: 0.2, rootMargin: '0px 0px -6% 0px' });
document.querySelectorAll('.rise, [data-play]').forEach((element) => seen.observe(element));
