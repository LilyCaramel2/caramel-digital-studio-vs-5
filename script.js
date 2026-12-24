const initializeSite = () => {
  document.querySelectorAll('header nav').forEach((nav, index) => {
    const button = document.createElement('button');
    const navId = nav.id || `primary-navigation-${index + 1}`;
    nav.id = navId;
    if (!nav.getAttribute('aria-label')) nav.setAttribute('aria-label', 'Primary navigation');
    button.className = 'mobile-nav-toggle lg:hidden';
    button.type = 'button';
    button.setAttribute('aria-label', 'Open navigation');
    button.setAttribute('aria-expanded', 'false');
    button.setAttribute('aria-controls', navId);
    button.textContent = '☰';
    nav.before(button);

    const closeNavigation = () => {
      const wasOpen = button.getAttribute('aria-expanded') === 'true';
      button.setAttribute('aria-expanded', 'false');
      button.setAttribute('aria-label', 'Open navigation');
      button.textContent = '☰';
      nav.classList.remove('mobile-nav-open');
      if (wasOpen) button.focus();
    };

    button.addEventListener('click', () => {
      const isOpen = button.getAttribute('aria-expanded') === 'true';
      button.setAttribute('aria-expanded', String(!isOpen));
      button.setAttribute('aria-label', isOpen ? 'Open navigation' : 'Close navigation');
      button.textContent = isOpen ? '☰' : '×';
      nav.classList.toggle('mobile-nav-open', !isOpen);
      if (!isOpen) nav.querySelector('a')?.focus();
    });

    nav.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeNavigation));
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') closeNavigation();
    });
  });

  document.querySelectorAll('form[data-enquiry-form]').forEach((form) => {
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      const accessKey = form.elements.access_key.value.trim();
      const status = form.querySelector('[data-form-status]');
      const submitButton = form.querySelector('button[type="submit"]');

      if (!accessKey || accessKey === 'YOUR_WEB3FORMS_ACCESS_KEY') {
        status.textContent = 'The enquiry form is not connected yet. Please email lily@carameldigitalstudio.com directly.';
        return;
      }

      status.textContent = 'Sending your enquiry…';
      submitButton.disabled = true;

      fetch('https://api.web3forms.com/submit', {
        method: 'POST',
        body: new FormData(form)
      })
        .then(async (response) => {
          const result = await response.json();
          if (!response.ok || !result.success) {
            throw new Error(result.message || 'The enquiry could not be sent. Please email directly instead.');
          }
          form.reset();
          status.textContent = 'Thank you. Your enquiry has been sent.';
        })
        .catch((error) => {
          status.textContent = error.message || 'The enquiry could not be sent. Please email directly instead.';
        })
        .finally(() => {
          submitButton.disabled = false;
        });
    });
  });
};

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initializeSite, { once: true });
} else {
  initializeSite();
}
