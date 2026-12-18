import os

from flask import Flask, jsonify, request

app = Flask(__name__)

productos = [
    {"id": 1, "nombre": "Producto 1", "cantidad": 10, "precio": 19.99},
    {"id": 2, "nombre": "Producto 2", "cantidad": 5, "precio": 29.99},
    {"id": 3, "nombre": "Producto 3", "cantidad": 8, "precio": 14.99},
]


#Requisitos de CORS
@app.after_request
def cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PATCH, PUT, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


#Endpoints
@app.route("/productos", methods=["GET"])
def retornar_productos():
    return jsonify(productos)

@app.route("/productos", methods=["POST"])
def agregar_productos():
    datos = request.get_json()

    producto = {
        "id": len(productos) + 1,
        "nombre": datos["nombre"],
        "cantidad": datos["cantidad"],
        "precio": datos["precio"]
    }

    productos.append(producto)
    return jsonify(producto), 201

#Inicio de la app
if __name__ == "__main__":
    app.run()
