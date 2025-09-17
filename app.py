from flask import Flask, jsonify, render_template,request

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Bienvenido al Sistema de Productos</h1>"

@app.route("/acercade")
def acerca_de():
    datos={
        "aplicacion": "Gestion de Productos",
        "version": 1.0,
        "autor": "Omar Huayhua Saavedra"
    }
    return jsonify(datos)

# Lista inicial de productos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]


# GET - Obtener todos los productos
@app.route("/api/productos/", methods=['GET'])
def mostar_productos():
    return jsonify(productos)

# GET - Obtener un producto específico por ID
@app.route("/api/productos/<int:producto_id>", methods=['GET'])
def conseguir_producto(producto_id):
    producto = None
    for p in productos:
        if p['id'] == producto_id:
            producto = p
            break
    if producto:
        return jsonify(producto)
    return jsonify({'error': 'Producto no encontrado'}), 404

# POST - Crear un nuevo producto
@app.route("/api/productos", methods=['POST'])
def crear_producto():
    nuevo_producto = {
        "id": len(productos) + 1,
        "nombre": request.json.get("nombre", ""),
        "precio": request.json.get("precio", 0)
    }
    productos.append(nuevo_producto)
    return jsonify({
        "mensaje": "Producto creado",
        "producto": nuevo_producto      
    }), 201

# DELETE - Eliminar un producto por ID
@app.route("/api/productos/<int:producto_id>", methods=['DELETE'])
def eliminar_producto(producto_id):
    global productos
    producto = None
    for p in productos:
        if p['id'] == producto_id:
            producto = p
            break
    if producto:
        productos = [p for p in productos if p['id'] != producto_id]
        return jsonify({'mensaje': 'Producto eliminado'}), 200
    return jsonify({'error': 'Producto no encontrado'}), 404

if __name__ == "__main__":
    app.run (debug=True)