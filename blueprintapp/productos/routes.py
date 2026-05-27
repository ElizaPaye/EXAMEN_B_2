# Librerías
from flask import request, render_template, redirect, url_for, Blueprint
# Base de datos
from blueprintapp.app import db
# Modelo
from blueprintapp.productos.models import Producto
# Blueprint
bp_productos = Blueprint('bp_productos',__name__,template_folder='templates')

@bp_productos.route("/")
def index():
    productos = Producto.query.all()
    return render_template(
        'productos/index.html',productos=productos)

@bp_productos.route("/create",methods=['GET', 'POST'])
def create():
    if request.method == 'GET':
        return render_template(
            'productos/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        precio = request.form.get('precio')
        stock = request.form.get('stock')

        # Crear objeto producto
        producto = Producto(nombre=nombre,precio=precio,stock=stock)
        # Guardar en BD
        db.session.add(producto)
        db.session.commit()
        # Redireccionar
        return redirect(url_for('bp_productos.index'))

