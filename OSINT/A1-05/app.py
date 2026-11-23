import os, time, unicodedata
from flask import Flask, request, render_template_string

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "SERIGY{leitura_a_frio_d96d0c}")
PET = "biscoito"          # primeiro pet
CIDADE = "estancia"       # cidade natal

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return "".join(s.lower().split())

POSTS = [
    ("há 2 sem", "Café frio, bloco de notas e mais uma terça. A rotina me acalma."),
    ("há 3 sem", "Thor (meu pastor alemão atual) destruiu o terceiro chinelo do mês. Alguém aceita um cachorro de 40kg?"),
    ("há 1 mês", "Fim de semana na orla de Atalaia, em Aracaju, onde moro há 9 anos. Pôr do sol imbatível."),
    ("há 2 meses", "Achei uma foto antiga: eu, de uniforme escolar, abraçado ao Biscoito, meu primeiro cachorro, um vira-lata caramelo que me acompanhou por 14 anos. Saudade eterna. 🐶"),
    ("há 3 meses", "Voltei à terra onde nasci, Estância, para o São João. Barracas, forró e o cheiro do milho assado de infância."),
    ("há 5 meses", "Quem disse que não gosto de gente? Só gosto de observar antes de falar."),
]

PAGE = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Caderno do Beto</title>
<style>
body{font-family:Georgia,serif;background:#f1ece2;color:#2b2420;max-width:640px;margin:2rem auto;padding:0 1rem}
h1{margin-bottom:.2rem} .sub{color:#7a6a5c;margin-top:0}
.post{background:#fffaf0;border-left:4px solid #b08d57;padding:.8rem 1rem;margin:1rem 0}
.post small{color:#8a7a6a} a.btn,button{background:#2b2420;color:#f1ece2;padding:.6rem 1rem;border:0;text-decoration:none;cursor:pointer;font-size:1rem}
input{padding:.5rem;width:100%;margin:.3rem 0 1rem;font-size:1rem;box-sizing:border-box}
.ok{border:2px solid #2d7a3e;padding:1rem;background:#eaf6ec} .err{border:2px solid #a33;padding:1rem;background:#fbeaea}
</style></head><body>
{{ body|safe }}
</body></html>"""

@app.route("/")
def perfil():
    posts = "".join(f'<div class="post"><small>{t}</small><p>{p}</p></div>' for t, p in POSTS)
    body = ('<h1>Beto Aragão</h1><p class="sub">@beto.observa · Aracaju, SE · "Eu vejo o que você não mostra."</p>'
            + posts + '<p><a class="btn" href="/recuperar">Recuperar acesso à conta</a></p>')
    return render_template_string(PAGE, body=body)

FORM = """<h1>Recuperar conta</h1><p class="sub">Conta: @beto.observa</p>
<form method="post"><label>Nome do seu primeiro animal de estimação</label>
<input name="pet" autocomplete="off"><label>Cidade onde você nasceu</label>
<input name="cidade" autocomplete="off"><button>Recuperar</button></form>
<p><a href="/">Voltar ao perfil</a></p>"""

@app.route("/recuperar", methods=["GET", "POST"])
def recuperar():
    if request.method == "GET":
        return render_template_string(PAGE, body=FORM)
    if norm(request.form.get("pet")) == PET and norm(request.form.get("cidade")) == CIDADE:
        body = f'<div class="ok"><h1>Acesso recuperado</h1><p>Você leu a pessoa direitinho.</p><p><b>{FLAG}</b></p></div>'
    else:
        time.sleep(1)
        body = '<div class="err"><p>Respostas incorretas.</p></div>' + FORM
    return render_template_string(PAGE, body=body)

@app.route("/health")
def health():
    return "ok"
