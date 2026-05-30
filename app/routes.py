from app        import app, db
from flask      import render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from datetime   import datetime
from typing     import Final
from functools  import wraps
from app.models import Produto, Categoria, Usuario
from app.forms  import ProdutoForm, LoginForm, UserRegisterForm
from app.controllers.controllerProduto import ControllerProduto

# Decorador para restringir acesso por nível
def role_required(roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated or current_user.role not in roles:
                flash('Você não tem permissão para acessar esta página.', 'danger')
                return redirect(url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@app.route('/')
def index():
    # Aberto a todos (Visitantes inclusos)
    return render_template("index.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = Usuario.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash(f'Bem-vindo, {user.username}!', 'success')
            return redirect(url_for('index'))
        flash('Usuário ou senha inválidos.', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Você saiu do sistema.', 'info')
    return redirect(url_for('index')) # Redireciona para o Dashboard (Visitante)


@app.route('/usuario/novo', methods=['GET', 'POST'])
@login_required
@role_required(['admin'])
def cadastrar_usuario():
    form = UserRegisterForm()
    if form.validate_on_submit():
        if Usuario.query.filter_by(username=form.username.data).first():
            flash('Este nome de usuário já existe.', 'danger')
        else:
            new_user = Usuario(username=form.username.data, role=form.role.data)
            new_user.set_password(form.password.data)
            db.session.add(new_user)
            db.session.commit()
            flash('Usuário cadastrado com sucesso!', 'success')
            return redirect(url_for('index'))
    return render_template('userRegister.html', form=form)

@app.route('/produtos')
def listar_produtos():
    # Aberto a todos (Visitantes inclusos)
    orderProduct_by = request.args.get('ordem', 'nome')
    produtos = ControllerProduto.product_order_by_price() if orderProduct_by == 'preco' else ControllerProduto.product_order_by_name()
    return render_template("productList.html", produtos=produtos, ordem_atual=orderProduct_by)

@app.route('/produto/<int:id>')
def visualizar_produto(id):
    # Aberto a todos para visualização
    product = ControllerProduto.product_get_by_id(id)
    return render_template("productDetails.html", produto=product)

@app.route('/produto/novo', methods=['GET', 'POST'])
@login_required
@role_required(['admin', 'comum'])
def cadastrar_produto():
    form = ProdutoForm()
    form.categoria_id.choices = [(c.id, c.name) for c in Categoria.query.order_by('name').all()]
    if form.validate_on_submit():
        form.saveData()
        flash('Produto cadastrado com sucesso!', 'success')
        return redirect(url_for('listar_produtos'))
    return render_template("productRegister.html", form=form, title="Cadastrar Novo Produto")

@app.route('/produto/editar/<int:id>', methods=['GET', 'POST'])
@login_required
@role_required(['admin', 'comum'])
def editar_produto(id):
    product = ControllerProduto.product_get_by_id(id)
    form = ProdutoForm(obj=product)
    form.categoria_id.choices = [(c.id, c.name) for c in Categoria.query.order_by('name').all()]
    if form.validate_on_submit():
        ControllerProduto.updateProduct(id, form)
        flash('Produto atualizado com sucesso!', 'success')
        return redirect(url_for('listar_produtos'))
    return render_template("productRegister.html", form=form, title="Editar Produto")

@app.route('/produto/excluir/<int:id>', methods=['POST'])
@login_required
@role_required(['admin'])
def excluir_produto(id):
    ControllerProduto.deleteProduct(id)
    flash('Produto excluído com sucesso!', 'success')
    return redirect(url_for('listar_produtos'))

@app.route('/categorias/relatorio')
@login_required
@role_required(['admin'])
def relatorio_categorias():
    relatorio = ControllerProduto.get_report_by_category()
    return render_template("productReport.html", relatorio=relatorio)
