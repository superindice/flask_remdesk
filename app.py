import hmac
import os

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ["FLASK_SECRET_KEY"]

PORTAL_PASSWORD = os.environ["PORTAL_PASSWORD"]
NOVNC_URL = os.environ["NOVNC_URL"]  # e.g. https://your-secured-viewer.example/vnc.html

@app.route("/", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        submitted = request.form.get("password", "")
        if hmac.compare_digest(submitted, PORTAL_PASSWORD):
            session["logged_in"] = True
            return redirect(url_for("desktop"))
        error = "Incorrect password."

    return render_template("login.html", error=error)

@app.get("/desktop")
def desktop():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("desktop.html", novnc_url=NOVNC_URL)

@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

