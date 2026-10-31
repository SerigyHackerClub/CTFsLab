const API_URL = "http://localhost:5500/login";

const form = document.getElementById("login-form");
const message = document.getElementById("message");

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  message.textContent = "Enviando...";
  message.className = "message";

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ username, password })
    });

    const data = await res.json();

    if (res.ok) {
      message.textContent = data.message || "Login bem sucedido!";
      message.classList.add("success");
    } else {
      message.textContent = data.error || "Usuário ou senha inválidos";
      message.classList.add("error");
    }
  } catch (err) {
    console.error(err);
    message.textContent = "Erro ao conectar com o backend. Verifique se ele está rodando.";
    message.classList.add("error");
  }
});
