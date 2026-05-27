# Librerias a usar en el modulo
from flask import request,render_template,redirect,url_for,Blueprint

# Referencia a la base de datos
from blueprintapp.app import db
# Modelos con los que interactura el modulo
from blueprintapp.clientes.models import Cliente

bp_clientes = Blueprint('bp_clientes',__name__,template_folder='templates')

@bp_clientes.route("/")
def index():
    clientes = Cliente.query.all()
    return render_template('clientes/index.html',clientes=clientes)

@bp_clientes.route("/create",methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('clientes/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        telefono = request.form.get('telefono')
        # Crear un objeto clientes
        Nuevo_cliente = Cliente(nombre=nombre,telefono=telefono)
        # Insertar en la bd a traves del ORM
        db.session.add(Nuevo_cliente)
        db.session.commit()
        # Redireccion al listado de clientess
        return redirect(url_for('bp_clientes.index'))
        
        


