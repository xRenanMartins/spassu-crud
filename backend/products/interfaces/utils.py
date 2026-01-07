"""
Utilitários para conversão entre entidades de domínio e DTOs
"""
from typing import Dict, Any
from products.domain.entities import Product


def product_to_dict(product: Product) -> Dict[str, Any]:
    """
    Converte entidade Product para dicionário.
    Útil para serialização em APIs.
    """
    return {
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': str(product.price),  # Decimal para string (JSON-safe)
        'stock': product.stock,
    }


