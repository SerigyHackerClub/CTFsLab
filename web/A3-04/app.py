import os, sqlite3, re
from flask import Flask, request, render_template_string

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "SERIGY{arquivo_morto_de_miami_metro_7e2e26}")
DB = "/tmp/miami.db"

def init_db():
    con = sqlite3.connect(DB); cur = con.cursor()
    cur.execute("DROP TABLE IF EXISTS laudos")
    cur.execute("CREATE TABLE laudos (id INTEGER, caso TEXT, resumo TEXT)")
    cur.executemany("INSERT INTO laudos VALUES (?,?,?)", [
        (1, "Homicídio em Little Havana", "Vítima identificada, caso encerrado."),
        (2, "Assalto em Coral Gables", "Suspeito preso em flagrante."),
        (3, "Incêndio suspeito", "Perícia aponta causa acidental."),
    ])
    cur.execute("DROP TABLE IF EXISTS cofre")
    cur.execute("CREATE TABLE cofre (segredo TEXT)")
    cur.execute("INSERT INTO cofre VALUES (?)", (FLAG,))
    con.commit(); con.close()

init_db()

PAGE = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Arquivo Morto - Miami Metro</title>
<style>body{font-family:system-ui,sans-serif;background:#10161c;color:#d8e2ec;max-width:700px;margin:2rem auto;padding:0 1rem}
input{padding:.5rem;width:70%;font-size:1rem} button{padding:.5rem 1rem;font-size:1rem}
table{width:100%;border-collapse:collapse;margin-top:1rem} td,th{border:1px solid #2c3a48;padding:.4rem;text-align:left}
</style></head><body><h2>Arquivo Morto &middot; Laudos Encerrados</h2>
<form><input name="id" value="{{ qid }}" placeholder="id do laudo"><button>Buscar</button></form>
{{ body|safe }}</body></html>"""

@app.route("/laudos")
def laudos():
    qid = request.args.get("id", "1")
    con = sqlite3.connect(DB); cur = con.cursor()
    # Vulnerabilidade intencional: concatenação direta na query (SQLi).
    query = f"SELECT id, caso, resumo FROM laudos WHERE id = {qid}"
    try:
        rows = cur.execute(query).fetchall()
        body = "<table><tr><th>id</th><th>caso</th><th>resumo</th></tr>" + \
               "".join(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td></tr>" for r in rows) + "</table>"
        if not rows:
            body += "<p>Nenhum resultado.</p>"
    except Exception as e:
        body = f"<p style='color:#e66'>Erro na consulta: {e}</p>"
    con.close()
    return render_template_string(PAGE, qid=qid, body=body)

@app.route("/")
def index():
    return render_template_string(PAGE, qid="1", body="<p>Use o parâmetro <code>id</code> para consultar um laudo arquivado.</p>")

@app.route("/health")
def health():
    return "ok"
