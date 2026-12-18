from flask import Flask, jsonify
from config import Config


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    @app.route("/")
    def home():

        return jsonify({
            "application": "ForenSight",
            "description": "Digital Forensics and File Integrity Analysis Platform",
            "status": "Running"
        })

    @app.route("/health")
    def health():

        return jsonify({
            "status": "healthy"
        })

    return app


if __name__ == "__main__":

    app = create_app()

    app.run(debug=True)