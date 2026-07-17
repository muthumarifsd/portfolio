
document.addEventListener('DOMContentLoaded', () => {
  const progressBar = document.getElementById('progress-bar');
  const themeToggle = document.getElementById('themeToggle');
  const body = document.body;

  const typingTarget = document.getElementById('typing');
  const titles = ["Professional Python Full Stack Developer", "Flask Developer", "Frontend Developer", "Backend Developer", "Problem Solver"];
  if (typingTarget && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    let titleIndex = 0, characterIndex = 0, deleting = false;
    const type = () => {
      const title = titles[titleIndex];
      typingTarget.textContent = title.slice(0, characterIndex);
      if (!deleting && characterIndex < title.length) { characterIndex += 1; return window.setTimeout(type, 48); }
      if (!deleting) { deleting = true; return window.setTimeout(type, 1450); }
      if (characterIndex > 0) { characterIndex -= 1; return window.setTimeout(type, 26); }
      deleting = false; titleIndex = (titleIndex + 1) % titles.length;
      return window.setTimeout(type, 250);
    };
    type();
  } else if (typingTarget) typingTarget.textContent = titles[0];

  const updateProgress = () => {
    if (!progressBar) return;
    const scrollTop = document.documentElement.scrollTop || document.body.scrollTop;
    const scrollHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const progress = scrollHeight > 0 ? (scrollTop / scrollHeight) * 100 : 0;
    progressBar.style.width = `${progress}%`;
  };

  updateProgress();
  window.addEventListener('scroll', updateProgress, { passive: true });

  const savedTheme = localStorage.getItem('portfolio-theme');
  if (savedTheme === 'light') {
    body.classList.add('light-theme');
    if (themeToggle) {
      themeToggle.innerHTML = '<i class="fa-solid fa-sun"></i>';
    }
  }

  themeToggle?.addEventListener('click', () => {
    body.classList.toggle('light-theme');
    const isLight = body.classList.contains('light-theme');
    localStorage.setItem('portfolio-theme', isLight ? 'light' : 'dark');
    themeToggle.innerHTML = isLight ? '<i class="fa-solid fa-sun"></i>' : '<i class="fa-solid fa-moon"></i>';
  });

  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (event) => {
      const targetId = anchor.getAttribute('href');
      if (!targetId || targetId === '#') return;

      const target = document.querySelector(targetId);
      if (target) {
        event.preventDefault();
        target.scrollIntoView({ behavior: 'smooth' });
      }
    });
  });

  const navLinks = document.querySelectorAll('.nav-links a[href^="#"]');
  const sections = Array.from(document.querySelectorAll('main section[id]'));

  const setActiveLink = () => {
    const scrollPosition = window.scrollY + 120;
    let currentSection = sections[0]?.id;

    sections.forEach((section) => {
      if (scrollPosition >= section.offsetTop) {
        currentSection = section.id;
      }
    });

    navLinks.forEach((link) => {
      link.classList.toggle('active', link.getAttribute('href') === `#${currentSection}`);
    });
  };

  setActiveLink();
  window.addEventListener('scroll', setActiveLink, { passive: true });
});
