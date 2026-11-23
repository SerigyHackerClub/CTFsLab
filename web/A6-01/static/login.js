const form = document.getElementById('login-form');
const errorBox = document.getElementById('form-error');
const submitBtn = form.querySelector('.submit-btn');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  errorBox.hidden = true;
  submitBtn.disabled = true;

  const username = document.getElementById('username').value.trim();
  const password = document.getElementById('password').value;

  try {
    const response = await fetch('/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'same-origin',
      body: JSON.stringify({ username, password }),
    });

    const data = await response.json();

    if (response.ok && data.ok) {
      window.location.assign(data.redirect || '/dashboard');
      return;
    }

    errorBox.textContent = data.error || 'Falha ao autenticar.';
    errorBox.hidden = false;
  } catch (err) {
    errorBox.textContent = 'Não foi possível contatar o terminal da Muralha.';
    errorBox.hidden = false;
  } finally {
    submitBtn.disabled = false;
  }
});
