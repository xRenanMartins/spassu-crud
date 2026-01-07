"""
Exceptions da camada de aplicação
"""
from typing import Optional


class ProductNotFoundError(Exception):
    """Exceção quando produto não é encontrado"""
    def __init__(self, product_id: int, message: Optional[str] = None):
        self.product_id = product_id
        self.message = message or f"Produto com ID {product_id} não encontrado"
        super().__init__(self.message)


class BusinessRuleViolationError(Exception):
    """Exceção quando regra de negócio é violada"""
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)



