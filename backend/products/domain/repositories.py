"""
Domain Repository Interfaces (Abstrações)
Seguindo DIP (Dependency Inversion Principle) - dependemos de abstrações
"""
from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import Product


class ProductRepositoryInterface(ABC):
    """
    Interface do repositório de produtos.
    Define o contrato sem implementação concreta.
    """
    
    @abstractmethod
    def create(self, product: Product) -> Product:
        """Cria um novo produto"""
        pass
    
    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """Busca produto por ID"""
        pass
    
    @abstractmethod
    def get_all(self) -> List[Product]:
        """Lista todos os produtos"""
        pass
    
    @abstractmethod
    def update(self, product: Product) -> Product:
        """Atualiza um produto existente"""
        pass
    
    @abstractmethod
    def delete(self, product_id: int) -> bool:
        """Remove um produto"""
        pass
    
    @abstractmethod
    def exists(self, product_id: int) -> bool:
        """Verifica se produto existe"""
        pass



