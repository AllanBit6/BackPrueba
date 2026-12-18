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
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PATCH, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


#Endpoints

@app.route('/', methods=['GET'])
def home():
    return(
        '''
        <div>
            <h1>SAludoo</h1>
        </div>
        '''
    )



@app.route('/saludo', methods=["GET"])
def saludar():

    saludo = {
        "mensaje":"Hola mundo"
    }

    return jsonify(saludo), 200


@app.route("/productos", methods=["GET"])
def retornar_productos():
    return jsonify(productos), 200


@app.route('/productos/<id>', methods=["GET"])
def retornar_producto(id):

    for producto in productos:
        if producto["id"] == int(id):
            return jsonify(producto)

    return jsonify({"mensaje":"No hubo coincidencias"})


@app.route('/productos', methods=["DELETE"])
def eliminar_productos():
    productos.clear()
    return jsonify({"mensaje":"Se eliminaron todos los productos"}), 200

@app.route('/productos/<id>', methods=["DELETE"])
def eliminar_producto(id):

    for producto in productos:
        if producto["id"] == int(id):
            productos.remove(producto)
            return jsonify({"mensaje":f"Se elimino el producto {productos}"}), 200

    return jsonify({"mensaje":"No hubo coincidencias"})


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
    app.run(debug=True)
