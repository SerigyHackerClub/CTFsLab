import os
from flask import Flask, request, make_response, render_template

app = Flask(__name__)

# A flag vem da variável de ambiente, para o CTFd/container poder injetar uma flag por time.
FLAG = os.environ.get("FLAG", "SERIGY{pilula_vermelha_59d3b4}")


def _render(role):
    if role == "admin":
        return render_template("matrix.html", flag=FLAG, admin=True)
    return render_template("matrix.html", flag=None, admin=False)


@app.route("/")
def index():
    # Vulnerabilidade intencional: o papel é confiado direto do cookie, sem assinatura.
    role = request.cookies.get("role")
    if role is None:
        resp = make_response(_render("user"))
        resp.set_cookie("role", "user")
        return resp
    return _render(role)


@app.route("/health")
def health():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
