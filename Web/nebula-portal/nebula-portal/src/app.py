import base64, hmac, json, os
from flask import Flask, request, make_response, render_template, redirect

app = Flask(__name__)

def read_flag():
    try:
        with open("/flag.txt") as f:
            return f.read().strip()
    except FileNotFoundError:
        return os.environ.get("FLAG", "FLAG{test_flag}")

def get_profile():
    raw = request.cookies.get("profile")
    if not raw:
        return None
    try:
        return json.loads(base64.b64decode(raw).decode())
    except Exception:
        return None

@app.route("/")
def index():
    return render_template("index.html", profile=get_profile())

@app.route("/submit", methods=["GET", "POST"])
def submit():
    result = None
    if request.method == "POST":
        guess = request.form.get("flag", "").strip()
        result = "ok" if hmac.compare_digest(guess.encode(), read_flag().encode()) else "bad"
    return render_template("submit.html", profile=get_profile(), result=result)

@app.route("/me")
def me():
    return render_template("me.html", profile=get_profile())

@app.route("/logout")
def logout():
    resp = make_response(redirect("/"))
    resp.delete_cookie("profile")
    return resp

@app.route("/login", methods=["POST"])
def login():
    name = request.form.get("username", "guest")[:32] or "guest"
    data = {"username": name, "role": "user"}
    resp = make_response(redirect("/"))
    resp.set_cookie("profile", base64.b64encode(json.dumps(data).encode()).decode())
    return resp

@app.route("/admin")
def admin():
    p = get_profile()
    if p and p.get("role") == "admin":
        return render_template("admin.html", flag=read_flag(), profile=p)
    return render_template("denied.html", profile=p), 403

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
