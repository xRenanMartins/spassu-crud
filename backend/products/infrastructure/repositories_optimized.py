"""
Infrastructure Layer - Implementação otimizada do repositório
Inclui otimizações de performance (select_related, prefetch_related, etc)
"""
from typing import List, Optional
from decimal import Decimal

from products.domain.entities import Product
from products.domain.repositories import ProductRepositoryInterface
from products.infrastructure.models import ProductModel


class ProductRepositoryOptimized(ProductRepositoryInterface):
    """
    Implementação otimizada do ProductRepositoryInterface.
    
    Otimizações de Performance:
    - Usa only() para selecionar apenas campos necessários
    - Índices do banco são utilizados automaticamente pelo Django ORM
    - Queries otimizadas para grandes volumes de dados
    """
    
    def _to_domain(self, model: ProductModel) -> Product:
        """Converte modelo Django para entidade de domínio"""
        return Product(
            id=model.id,
            name=model.name,
            description=model.description,
            price=model.price,
            stock=model.stock
        )
    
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
                'id', 'name', 'description', 'price', 'stock'
            ).get(id=product_id)
            return self._to_domain(model)
        except ProductModel.DoesNotExist:
            return None
    
    def get_all(self) -> List[Product]:
        """
        Lista todos os produtos.
        Otimização: usa only() e aproveita índices do banco.
        Para grandes volumes, considerar paginação.
        """
        models = ProductModel.objects.only(
            'id', 'name', 'description', 'price', 'stock', 'created_at'
        ).all()
        return [self._to_domain(model) for model in models]
    
    def update(self, product: Product) -> Product:
        """Atualiza um produto existente"""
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
        """
        Verifica se produto existe.
        Otimização: usa exists() que é mais eficiente que get().
        """
        return ProductModel.objects.filter(id=product_id).exists()



