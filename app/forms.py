from flask_wtf          import FlaskForm
from wtforms            import StringField, FloatField, IntegerField, DateField, SelectField, SubmitField, PasswordField
from wtforms.validators import DataRequired, NumberRange, Optional, Length, EqualTo
from app.models         import Produto, Usuario
from app.controllers.controllerProduto import ControllerProduto

class LoginForm(FlaskForm):
    username = StringField('Usuário', validators=[DataRequired()])
    password = PasswordField('Senha', validators=[DataRequired()])
    submit   = SubmitField('Entrar')

class UserRegisterForm(FlaskForm):
    username = StringField('Usuário', validators=[DataRequired(), Length(min=4, max=20)])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirmar Senha', validators=[DataRequired(), EqualTo('password')])
    # Removida a opção visitante, pois visitantes não precisam de conta
    role     = SelectField('Nível de Acesso', choices=[('admin', 'Administrador'), ('comum', 'Usuário Comum')], validators=[DataRequired()])
    submit   = SubmitField('Cadastrar Usuário')


class ProdutoForm(FlaskForm):
    name               = StringField('Nome do Produto',           validators=[DataRequired()])
    price              = FloatField('Preço',                      validators=[DataRequired(), NumberRange(min = 0.01)])
    quantity           = IntegerField('Quantidade Disponível',    validators=[DataRequired(), NumberRange(min = 0)])
    manufacturing_date = DateField('Data de Fabricação',          validators=[DataRequired()], format='%Y-%m-%d')
    expiration_date    = DateField('Data de Validade (Opcional)', format='%Y-%m-%d', validators=[Optional()])
    manufacturer       = StringField('Fabricante',                validators=[DataRequired()])
    categoria_id       = SelectField('Categoria', coerce = int, validators=[DataRequired()])
    submit             = SubmitField('Salvar Produto')

    def saveData(self):
        new_product = Produto(
            name               = self.name.data,
            price              = self.price.data,
            quantity           = self.quantity.data,
            manufacturing_date = self.manufacturing_date.data,
            expiration_date    = self.expiration_date.data,
            manufacturer       = self.manufacturer.data,
            categoria_id       = self.categoria_id.data)
        ControllerProduto.registerNewProduct(new_product)
