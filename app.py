from flask import Flask, render_template

from api import api


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(api)
    @app.get("/")
    def index():
        return render_template("index.html")
    return app


if __name__ == "__main__":
    create_app().run(debug=True)