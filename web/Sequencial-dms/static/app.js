const lookupForm = document.querySelector("#lookup-form");
const recordIDInput = document.querySelector("#record-id");
const resultArea = document.querySelector("#result-area");

async function requestJSON(url) {
  const response = await fetch(url, {
    headers: { "X-Lab-User": "dante" },
  });
  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.error || `Falha na requisição (${response.status})`);
  }
  return data;
}

async function lookupRecord(id) {
  if (!id || !/^[1-9]\d*$/.test(id)) {
    showError("Informe um ID composto apenas por números.");
    return;
  }
  resultArea.innerHTML = '<div class="loading">Consultando ID…</div>';
  try {
    const item = await requestJSON(`/api/records/${encodeURIComponent(id)}`);
    const isOtherOwner = item.owner_id !== "dante";
    resultArea.innerHTML = `
      <article class="result-card">
        <div class="result-heading">
          <span class="result-label">ARMA ENCONTRADA</span>
          <span class="result-id"></span>
        </div>
        <h2 class="result-name"></h2>
        <p class="result-value"></p>
        <div class="result-owner"></div>
        ${isOtherOwner ? '<div class="result-warning"><span aria-hidden="true">!</span> Arma de outro usuário acessível pela sessão de Dante.</div>' : ""}
      </article>`;
    resultArea.querySelector(".result-id").textContent = `#${item.id}`;
    resultArea.querySelector(".result-name").textContent = item.name;
    resultArea.querySelector(".result-value").textContent = item.value;
    resultArea.querySelector(".result-owner").textContent = `PROPRIETÁRIO · ${item.owner_id}`;
  } catch (error) {
    showError(error.message);
  }
}

function showError(message) {
  resultArea.innerHTML = '<div class="error-card"><span class="error-title">Consulta não concluída</span><span class="error-message"></span></div>';
  resultArea.querySelector(".error-message").textContent = message;
}

lookupForm.addEventListener("submit", (event) => {
  event.preventDefault();
  lookupRecord(recordIDInput.value);
});
