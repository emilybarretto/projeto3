from app      import db, login_manager
from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))

class Usuario(db.Model, UserMixin):
    id       = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    # Níveis: 'admin', 'comum', 'visitante'
    role     = db.Column(db.String(20), nullable=False, default='visitante')

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    def is_admin(self):
        return self.role == 'admin'
    
    def is_comum(self):
        return self.role in ['admin', 'comum']

class Categoria(db.Model):
    id   = db.Column(db.Integer,    primary_key = True,  autoincrement = True)
    name = db.Column(db.String(50), nullable    = True, unique         = True)
    products = db.relationship('Produto', backref = 'categoria', lazy = True)

class Produto(db.Model):
    id                 = db.Column(db.Integer,     primary_key = True)
    registerDate       = db.Column(db.DateTime,    nullable    = True, default = datetime.utcnow)
    name               = db.Column(db.String(100), nullable    = True)
    price              = db.Column(db.Float,       nullable    = True)
    quantity           = db.Column(db.Integer,     nullable    = True)
    manufacturing_date = db.Column(db.Date,        nullable    = True)
    expiration_date    = db.Column(db.Date,        nullable    = True)
    manufacturer       = db.Column(db.String(100), nullable    = True)
    categoria_id       = db.Column(db.Integer, db.ForeignKey('categoria.id'), nullable = True)
