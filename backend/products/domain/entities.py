"""
Domain Entities - Regras de negócio puras, sem dependências de frameworks
"""
from dataclasses import dataclass
from typing import Optional
from decimal import Decimal


@dataclass
class Product:
    """
    Entidade de domínio Product.
    Contém apenas regras de negócio, sem dependências de ORM ou frameworks.
    """
    id: Optional[int]
    name: str
    description: str
    price: Decimal
    stock: int
    
    def __post_init__(self):
        """Validações de negócio aplicadas após inicialização"""
        self._validate_name()
        self._validate_price()
        self._validate_stock()
        self._validate_description()
    
    def _validate_name(self):
        """Regra de negócio: nome deve ter entre 3 e 100 caracteres"""
        if not self.name or len(self.name.strip()) < 3:
            raise ValueError("Nome do produto deve ter pelo menos 3 caracteres")
        if len(self.name) > 100:
            raise ValueError("Nome do produto não pode exceder 100 caracteres")
    
    def _validate_price(self):
        """Regra de negócio: preço deve ser positivo"""
        if self.price <= 0:
            raise ValueError("Preço deve ser maior que zero")
        if self.price > 999999.99:
            raise ValueError("Preço não pode exceder 999999.99")
    
    def _validate_stock(self):
        """Regra de negócio: estoque não pode ser negativo"""
        if self.stock < 0:
            raise ValueError("Estoque não pode ser negativo")
    
    def _validate_description(self):
        """Regra de negócio: descrição deve ter no máximo 500 caracteres"""
        if len(self.description) > 500:
            raise ValueError("Descrição não pode exceder 500 caracteres")
    
    def reduce_stock(self, quantity: int) -> None:
        """
        Regra de negócio: reduzir estoque.
        Não permite estoque negativo.
        """
        if quantity <= 0:
            raise ValueError("Quantidade deve ser maior que zero")
        if self.stock < quantity:
            raise ValueError(f"Estoque insuficiente. Disponível: {self.stock}")
        self.stock -= quantity
    
    def increase_stock(self, quantity: int) -> None:
        """
        Regra de negócio: aumentar estoque.
        """
        if quantity <= 0:
            raise ValueError("Quantidade deve ser maior que zero")
        self.stock += quantity
    
    def is_available(self) -> bool:
        """Regra de negócio: produto está disponível se tem estoque"""
        return self.stock > 0



