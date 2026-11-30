import os
from flask import Flask, request, render_template_string

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "SERIGY{padrao_de_trinity_7629c2}")
FRAG = os.environ.get("FRAG", "FRAG-3:0")
RESPOSTA = "igreja"  # local do próximo crime, pelo padrão (igreja -> escritório -> casa, repetindo)

POSTS = [
    ("12/03", "Casa #1 vistoriada.", "Residência simples, bairro Kendall."),
    ("12/03", "Escritório #1 vistoriado.", "Prédio comercial, Downtown."),
    ("13/03", "Igreja #1 vistoriada.", "Capela pequena, bairro Hialeah."),
    ("15/03", "Casa #2 vistoriada.", "Residência de dois andares, Brickell."),
    ("15/03", "Escritório #2 vistoriado.", "Sala comercial alugada, Coral Gables."),
    ("16/03", "Igreja #2 vistoriada.", "Templo antigo, bairro Allapattah."),
    ("18/03", "Casa #3 vistoriada.", "Casa geminada, Little Havana."),
    ("18/03", "Escritório #3 vistoriado.", "Consultório médico, Westchester."),
]

PAGE = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Mural de Ocorrências</title>
<style>body{font-family:Georgia,serif;background:#0d0d0d;color:#cfcfcf;max-width:680px;margin:2rem auto;padding:0 1rem}
.post{border-left:3px solid #7a1f1f;padding:.6rem 1rem;margin:.8rem 0;background:#161616}
small{color:#8a8a8a} input{padding:.5rem;width:60%} button{padding:.5rem 1rem}
.ok{border:2px solid #2d7a3e;padding:1rem;background:#102a14}.err{border:2px solid #a33;padding:1rem;background:#2a1010}
</style></head><body><h2>Mural de Ocorrências &middot; Padrão de Trinity</h2>{{ body|safe }}</body></html>"""

@app.route("/", methods=["GET", "POST"])
def index():
    posts = "".join(f'<div class="post"><small>{d}</small><p><b>{t}</b><br>{o}</p></div>' for d, t, o in POSTS)
    form = ('<form method="post"><p>Pelo padrão (casa &rarr; escritório &rarr; igreja, repetindo), '
            'qual é o tipo de local da próxima ocorrência?</p>'
            '<input name="resp" placeholder="casa / escritorio / igreja"><button>Responder</button></form>')
    body = f"<p>Investigue as datas e a ordem dos locais abaixo.</p>{posts}{form}"
    if request.method == "POST":
        r = (request.form.get("resp") or "").strip().lower()
        if r in ("igreja",):
            body = (f'<div class="ok"><h3>Padrão identificado.</h3><p><b>{FLAG}</b></p>'
                    f'<p>Fragmento do Guardião: <b>{FRAG}</b></p>'
                    '<p>Pista: o próximo endereço fica num prédio de Nova York, a E Corp.</p></div>')
        else:
            body = '<div class="err">Não é esse o padrão. Observe a ordem das datas.</div>' + posts + form
    return render_template_string(PAGE, body=body)

@app.route("/health")
def health():
    return "ok"
