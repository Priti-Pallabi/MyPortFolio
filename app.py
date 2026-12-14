from flask import Flask, render_template, request, redirect, url_for, flash
import os
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-development-only-change-before-deploy")
DB_PATH = Path(os.environ.get("DATABASE_PATH", Path(__file__).with_name("portfolio.db")))


def init_db():
    """Create the contact-message table if it does not already exist."""
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


# Gunicorn imports this module instead of running it as __main__.
init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please complete all contact form fields.", "error")
        return redirect(url_for("home") + "#contact")

    if len(name) > 80 or len(email) > 120 or len(message) > 2000:
        flash("Please keep your details within the allowed length.", "error")
        return redirect(url_for("home") + "#contact")

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            "INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )

    flash("Thank you! Your message has been saved.", "success")
    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    app.run(debug=True)
