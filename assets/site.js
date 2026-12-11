const header = document.querySelector('.header');
const menu = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
const languages = document.querySelector('.languages');

header.classList.add('enhanced');
menu.hidden = false;

function closeMenu() {
  menu.setAttribute('aria-expanded', 'false');
}

menu.addEventListener('click', () => {
  const opening = menu.getAttribute('aria-expanded') === 'false';
  menu.setAttribute('aria-expanded', String(opening));
  if (opening) languages.open = false;
});

languages.addEventListener('toggle', () => {
  if (languages.open) closeMenu();
});

navigation.addEventListener('click', (event) => {
  if (event.target.closest('a')) closeMenu();
});

document.addEventListener('click', (event) => {
  if (header.contains(event.target)) return;
  closeMenu();
  languages.open = false;
});

document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape') return;
  if (languages.open) {
    languages.open = false;
    languages.querySelector('summary').focus();
  } else if (menu.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    if (menu.getClientRects().length) menu.focus();
  }
});

// The interim mode prepares a message locally; it does not claim delivery.
const contactForm = document.querySelector('.contact-form[data-mode="email"]');
if (contactForm) {
  contactForm.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!contactForm.reportValidity()) return;
    const data = new FormData(contactForm);
    const body = ['name', 'email', 'activity', 'message'].map((key) => key + ': ' + data.get(key)).join('\n\n');
    window.location.href = contactForm.action + '?subject=' + encodeURIComponent(data.get('subject')) + '&body=' + encodeURIComponent(body);
  });
}

// Direct submission: preserve fields on error; clear only after provider success.
const directForm = document.querySelector('.contact-form[data-mode="web3forms"]');
if (directForm) {
  const status = directForm.querySelector('#form-status');
  const submit = directForm.querySelector('button[type="submit"]');
  directForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (submit.disabled || !directForm.reportValidity()) return;
    submit.disabled = true;
    status.textContent = status.dataset.sending;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch(directForm.action, {
        method: 'POST', body: new FormData(directForm),
        headers: { Accept: 'application/json' }, signal: controller.signal
      });
      const result = await response.json();
      if (!response.ok || result.success !== true) throw new Error('Submission not confirmed');
      directForm.reset();
      status.textContent = status.dataset.success;
    } catch {
      status.textContent = status.dataset.error;
    } finally {
      clearTimeout(timer);
      submit.disabled = false;
    }
  });
}
