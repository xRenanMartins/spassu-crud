"""
Infrastructure Layer - Implementação concreta dos repositórios
Implementa as interfaces definidas no domain
"""
from typing import List, Optional
from decimal import Decimal

from products.domain.entities import Product
from products.domain.repositories import ProductRepositoryInterface
from products.infrastructure.models import ProductModel


class ProductRepository(ProductRepositoryInterface):
    """
    Implementação concreta do ProductRepositoryInterface usando Django ORM.
    Faz a ponte entre a entidade de domínio (Product) e o modelo Django (ProductModel).
    """
    
    def _to_domain(self, model: ProductModel) -> Product:
        """
        Converte modelo Django para entidade de domínio.
        A entidade Product não inclui timestamps (são detalhes de infraestrutura).
        """
        return Product(
            id=model.id,
            name=model.name,
            description=model.description,
            price=model.price,
            stock=model.stock
        )
    
    def _get_timestamps(self, model: ProductModel) -> dict:
        """
        Retorna timestamps do modelo (para serialização).
        Separado da entidade de domínio pois timestamps são detalhes de infraestrutura.
        """
        return {
            'created_at': model.created_at if hasattr(model, 'created_at') else None,
            'updated_at': model.updated_at if hasattr(model, 'updated_at') else None,
        }
    
    def _to_model(self, product: Product) -> ProductModel:
        """Converte entidade de domínio para modelo Django"""
        if product.id:
            model = ProductModel.objects.get(id=product.id)
            model.name = product.name
            model.description = product.description
            model.price = product.price
            model.stock = product.stock
        else:
            model = ProductModel(
                name=product.name,
                description=product.description,
                price=product.price,
                stock=product.stock
            )
        return model
    
    def create(self, product: Product) -> Product:
        """Cria um novo produto no banco de dados"""
        model = self._to_model(product)
        model.save()
        return self._to_domain(model)
    
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """
        Busca produto por ID.
        Otimização: usa only() para carregar apenas campos necessários.
        """
        try:
            model = ProductModel.objects.only(
                'id', 'name', 'description', 'price', 'stock', 'created_at', 'updated_at'
            ).get(id=product_id)
            return self._to_domain(model)
        except ProductModel.DoesNotExist:
            return None
    
    def get_by_id_with_timestamps(self, product_id: int) -> Optional[tuple]:
        """
        Busca produto por ID retornando também timestamps.
        Retorna tupla (Product, timestamps_dict).
        """
        try:
            model = ProductModel.objects.get(id=product_id)
            product = self._to_domain(model)
            timestamps = self._get_timestamps(model)
            return product, timestamps
        except ProductModel.DoesNotExist:
            return None
    
    def get_all(self) -> List[Product]:
        """
        Lista todos os produtos.
        Otimização: usa only() e aproveita índices do banco.
        Para grandes volumes, considerar paginação.
        """
        models = ProductModel.objects.only(
            'id', 'name', 'description', 'price', 'stock', 'created_at', 'updated_at'
        ).all()
        return [self._to_domain(model) for model in models]
    
    def get_all_with_timestamps(self) -> List[tuple]:
        """
        Lista todos os produtos com timestamps.
        Retorna lista de tuplas (Product, timestamps_dict).
        """
        models = ProductModel.objects.all()
        return [
            (self._to_domain(model), self._get_timestamps(model))
            for model in models
        ]
    
    def update(self, product: Product) -> Product:
        """
        Atualiza um produto existente.
        Otimização: usa update_fields para atualizar apenas campos modificados.
        """
        if not product.id:
            raise ValueError("Produto deve ter ID para atualização")
        model = self._to_model(product)
        model.save(update_fields=['name', 'description', 'price', 'stock', 'updated_at'])
        return self._to_domain(model)
    
    def delete(self, product_id: int) -> bool:
        """Remove um produto"""
        try:
            ProductModel.objects.get(id=product_id).delete()
            return True
        except ProductModel.DoesNotExist:
            return False
    
    def exists(self, product_id: int) -> bool:
        """Verifica se produto existe"""
        return ProductModel.objects.filter(id=product_id).exists()

