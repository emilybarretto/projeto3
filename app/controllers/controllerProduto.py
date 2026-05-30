from app.models import Produto, Categoria
from app        import db
from sqlalchemy import func

class ControllerProduto():
    @classmethod
    def registerNewProduct(cls, product: Produto):
        db.session.add(product)
        db.session.commit()
    
    @classmethod
    def updateProduct(cls, id, data):
        product = Produto.query.get_or_404(id)
        product.name = data.name.data
        product.price = data.price.data
        product.quantity = data.quantity.data
        product.manufacturing_date = data.manufacturing_date.data
        product.expiration_date = data.expiration_date.data
        product.manufacturer = data.manufacturer.data
        product.categoria_id = data.categoria_id.data
        db.session.commit()

    @classmethod
    def deleteProduct(cls, id):
        product = Produto.query.get_or_404(id)
        db.session.delete(product)
        db.session.commit()

    @classmethod
    def product_order_by_name(cls):
        return Produto.query.order_by(Produto.name).all()

    @classmethod
    def product_order_by_price(cls):
        return Produto.query.order_by(Produto.price).all()
    
    @classmethod
    def product_get_by_id(cls, id):
        return Produto.query.get_or_404(id)

    @classmethod
    def get_report_by_category(cls):
        # Consulta que agrupa produtos por categoria e conta a quantidade
        # Retorna uma lista de tuplas: (nome_categoria, quantidade)
        return db.session.query(Categoria.name, func.count(Produto.id)).\
            join(Produto, Categoria.id == Produto.categoria_id).\
            group_by(Categoria.name).all()
