const flagBox = document.getElementById('flag-box');
const flagError = document.getElementById('flag-error');
const logoutBtn = document.getElementById('logout-btn');

async function loadFlag() {
  try {
    const response = await fetch('/api/flag', {
      method: 'GET',
      credentials: 'same-origin',
    });

    if (response.status === 401) {
      window.location.replace('/');
      return;
    }

    const data = await response.json();
    if (!response.ok || !data.flag) {
      throw new Error(data.error || 'Falha ao ler o relatório.');
    }

    flagBox.innerHTML = '';
    const label = document.createElement('span');
    label.className = 'flag-label';
    label.textContent = 'FLAG';
    const value = document.createElement('span');
    value.className = 'flag-value';
    value.textContent = data.flag;
    flagBox.append(label, value);
  } catch (err) {
    flagError.textContent = err.message;
    flagError.hidden = false;
  }
}

logoutBtn.addEventListener('click', async () => {
  await fetch('/api/logout', { method: 'POST', credentials: 'same-origin' });
  window.location.replace('/');
});

loadFlag();
