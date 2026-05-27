from flask import request, render_template, redirect, url_for, Blueprint
from blueprintapp.app import db
from blueprintapp.pedidos.models import Pedido
from blueprintapp.clientes.models import Cliente
from blueprintapp.productos.models import Producto

bp_pedidos = Blueprint('bp_pedidos',__name__,template_folder='templates')

@bp_pedidos.route("/")
def index():
    pedidos = Pedido.query.all()
    return render_template('pedidos/index.html',pedidos=pedidos)

@bp_pedidos.route("/create", methods=["GET", "POST"])
def create():
    if request.method == 'GET':
        clientes = Cliente.query.all()
        productos = Producto.query.all()
        return render_template('pedidos/create.html', clientes=clientes, productos=productos)

    monto = request.form.get('monto')
    cliente_id = request.form.get('cliente_id')
    producto_id = request.form.get('producto_id')

    if not monto or not cliente_id or not producto_id:
        return "Datos incompletos", 400

    pedido = Pedido(
        monto=float(monto),
        cliente_id=int(cliente_id),
        producto_id=int(producto_id)
    )

    db.session.add(pedido)
    db.session.commit()

    return redirect(url_for('bp_pedidos.index'))