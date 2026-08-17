"""Standalone public Privacy Policy service for DigiDARA Jobs."""

import os

from flask import Flask, redirect, render_template

app = Flask(__name__)


@app.after_request
def security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; style-src 'self'; img-src 'self' data:; "
        "base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
    )
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    return response


@app.get("/")
def index():
    return redirect("/privacy", code=302)


@app.get("/privacy")
def privacy():
    return render_template(
        "privacy.html",
        contact_email=os.getenv(
            "PRIVACY_CONTACT_EMAIL", "privacy@YOUR-DOMAIN.com"
        ).strip(),
        effective_date=os.getenv(
            "PRIVACY_POLICY_EFFECTIVE_DATE", "2026-08-17"
        ).strip(),
    )


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
