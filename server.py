import os

from flask import Flask, jsonify, request

app = Flask(__name__)
productos = [
    {"id": 1, "nombre": "Producto 1", "cantidad": 10, "precio": 19.99},
    {"id": 2, "nombre": "Producto 2", "cantidad": 5, "precio": 29.99},
    {"id": 3, "nombre": "Producto 3", "cantidad": 8, "precio": 14.99},
]


@app.after_request
def cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@app.route("/productos", methods=["GET", "POST"])
def gestionar_productos():
    if request.method == "GET":
        return jsonify(productos)
    producto = {"id": len(productos) + 1, **request.json}
    productos.append(producto)
    return jsonify(producto), 201


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 3000)))
