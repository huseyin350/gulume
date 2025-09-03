# bot.py
import os
from flask import Flask, render_template, send_from_directory, redirect

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/kalp")
def kalp():
    return render_template("kalp.html")

# statik medya (mp3 vb.) doğrudan static klasöründen servis edilir
@app.route("/sarki.mp3")
def sarki():
    return send_from_directory(app.static_folder, "sarki.mp3")

# yardımcı redirect endpoint (isteğe bağlı)
@app.route("/next")
def next_route():
    return redirect("/kalp")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
