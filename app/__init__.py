from flask            import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate    import Migrate
from flask_login      import LoginManager
from typing           import Final

DB_CONECTION: Final[str] = 'mysql+mysqlconnector' 
DB_USER:      Final[str] = 'seu_usuario_do_banco'
DB_PASSWORD:  Final[str] = 'senha_do_usuario_do_banco'
DB_HOST:      Final[str] = 'localhost'
DB_PORT:      Final[str] = '3306'
DB_NAME:      Final[str] = 'nome_do_banco'

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']        = f"{DB_CONECTION}://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config["SECRET_KEY"]                     = 'sdaddasda4sdasd4s5d-4a6sdas84!!d8as49ds48'

db      = SQLAlchemy(app)
migrate = Migrate(app, db)

login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message = "Por favor, faça login para acessar esta página."
login_manager.login_message_category = "info"

from app.routes import *
from app.models import Categoria, Produto, Usuario

with app.app_context():
    # Cria categorias iniciais
    if not Categoria.query.first():
        cat1 = Categoria(name = "Eletrônicos")
        cat2 = Categoria(name = "Alimentos")
        cat3 = Categoria(name = "Vestuário")
        db.session.add_all([cat1, cat2, cat3])
        db.session.commit()
    
    # Cria admin inicial se não existir
    if not Usuario.query.filter_by(username='admin').first():
        admin = Usuario(username='admin', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
