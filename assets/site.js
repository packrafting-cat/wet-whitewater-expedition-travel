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

// Direct submission: lock immediately, preserve data on error, and require
// an explicit new enquiry after successful delivery.
const directForm = document.querySelector('.contact-form[data-mode="web3forms"]');
if (directForm) {
  const status = directForm.querySelector('#form-status');
  const submit = directForm.querySelector('button[type="submit"]');
  const label = submit.querySelector('.submit-label');
  const fields = directForm.querySelector('fieldset');
  const newEnquiry = directForm.querySelector('.new-enquiry');
  let state = 'idle';

  function setState(next) {
    state = next;
    directForm.dataset.state = next;
    directForm.setAttribute('aria-busy', String(next === 'sending'));
    fields.disabled = next === 'sending' || next === 'success';
    submit.disabled = fields.disabled;
    label.textContent = next === 'sending' ? submit.dataset.sending :
      next === 'success' ? submit.dataset.sent : submit.dataset.idle;
    status.textContent = next === 'idle' ? '' : status.dataset[next];
    newEnquiry.hidden = next !== 'success';
  }

  newEnquiry.addEventListener('click', () => {
    directForm.reset();
    setState('idle');
    directForm.querySelector('[name="name"]').focus();
  });

  directForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (state === 'sending' || state === 'success' || !directForm.reportValidity()) return;
    const data = new FormData(directForm);
    setState('sending');
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch(directForm.action, {
        method: 'POST', body: data,
        headers: { Accept: 'application/json' }, signal: controller.signal
      });
      const result = await response.json();
      if (!response.ok || result.success !== true) throw new Error('Submission not confirmed');
      setState('success');
    } catch {
      setState('error');
    } finally {
      clearTimeout(timer);
      status.focus({preventScroll:true});
      status.scrollIntoView({block:'nearest', behavior:'auto'});
    }
  });
}
