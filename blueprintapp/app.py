from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_inventario.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    migrate.init_app(app,db)
    
    # 1. Importación del blueprint (Para cada modulo)
    from blueprintapp.clientes.routes import bp_clientes
    from blueprintapp.core.routes import bp_core
    from blueprintapp.pedidos.routes import bp_pedidos
    from blueprintapp.productos.routes import bp_productos
    
    # 2. Registrar el blueprint (Para cada modulo)
    app.register_blueprint(bp_clientes,url_prefix="/clientes")
    app.register_blueprint(bp_core,url_prefix="/")
    app.register_blueprint(bp_pedidos,url_prefix="/pedidos")
    app.register_blueprint(bp_productos,url_prefix="/productos")
    

    
    #Crear tablas automaticamente
    with app.app_context():
        db.create_all()
    
    return app