from flask import Flask, jsonify, request

from app.db import connect


def create_app(db_path=":memory:"):
    app = Flask(__name__)
    app.config["DB"] = connect(db_path)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.get("/devices")
    def list_devices():
        rows = app.config["DB"].execute(
            "SELECT serial, product_line, firmware FROM devices ORDER BY serial"
        ).fetchall()
        return jsonify([dict(r) for r in rows])

    @app.get("/devices/search")
    def search_devices():
        product_line = request.args.get("product_line", "")
        query = (
            "SELECT serial, product_line, firmware FROM devices "
            f"WHERE product_line = '{product_line}' ORDER BY serial"
        )
        rows = app.config["DB"].execute(query).fetchall()
        return jsonify([dict(r) for r in rows])

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=8080)
