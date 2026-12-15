import os

from flask import Flask, render_template

import settings
from api import api


def ai_label() -> str:
    if settings.ai_mode() == "claude":
        return f"Claude ({settings.ai_model()})"
    return "rule-based mock (no AI)"


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(api)

    @app.get("/")
    def index():
        return render_template("index.html", ai_label=ai_label())

    return app


if __name__ == "__main__":
    # Debug mode only when FLASK_DEBUG=1 is set, never by default (D2 risk: debug pages in production)
    create_app().run(debug=os.getenv("FLASK_DEBUG") == "1")