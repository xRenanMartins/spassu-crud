"""
Infrastructure Layer - Models Django (ORM)
Apenas persistência, sem regras de negócio
"""
from django.db import models


class ProductModel(models.Model):
    """
    Model Django para persistência no banco de dados.
    Não contém regras de negócio - apenas mapeamento ORM.
    
    Otimizações de Performance:
    - Índices em campos frequentemente consultados (name, created_at)
    - Índice composto para buscas por nome e data
    """
    name = models.CharField(max_length=100, db_index=True)  # Índice para buscas
    description = models.TextField(max_length=500)
    price = models.DecimalField(max_digits=8, decimal_places=2, db_index=True)  # Índice para ordenação
    stock = models.IntegerField(db_index=True)  # Índice para filtros de estoque
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)  # Índice para ordenação
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'products'
        ordering = ['-created_at']  # Ordenação padrão otimizada
        indexes = [
            models.Index(fields=['name', 'created_at']),  # Índice composto
            models.Index(fields=['stock', 'created_at']),  # Para filtros de disponibilidade
        ]
    
    def __str__(self):
        return f"{self.name} - R$ {self.price}"

