from blueprintapp.app import db
from datetime import date

class Pedido(db.Model):
    __tablename__ = "pedidos"

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, default=date.today, nullable=False)
    monto = db.Column(db.Float, nullable=False)

    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)

    cliente = db.relationship('Cliente', backref='pedidos')
    producto = db.relationship('Producto', backref='pedidos')

    def __repr__(self):
        return f"<PEDIDO: {self.id} - {self.monto}>"