"""
Interfaces Layer - Serializers (DTOs)
Responsáveis apenas por validação de entrada e transformação de dados
NÃO contém regras de negócio
"""
from rest_framework import serializers
from decimal import Decimal


class ProductSerializer(serializers.Serializer):
    """
    Serializer para validação e transformação de dados da API.
    Valida apenas formato e tipos, não regras de negócio.
    """
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100, required=True)
    description = serializers.CharField(max_length=500, required=True)
    price = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        required=True,
        min_value=Decimal('0.01')
    )
    stock = serializers.IntegerField(required=True, min_value=0)
    created_at = serializers.DateTimeField(read_only=True, required=False, allow_null=True)
    updated_at = serializers.DateTimeField(read_only=True, required=False, allow_null=True)
    
    def to_representation(self, instance):
        """
        Converte a entidade Product (dataclass) para dicionário.
        Aceita também tuplas (Product, timestamps_dict) ou dicionários.
        """
        # Se for tupla (Product, timestamps), extrai ambos
        if isinstance(instance, tuple) and len(instance) == 2:
            product, timestamps = instance
            data = {
                'id': product.id,
                'name': product.name,
                'description': product.description,
                'price': str(product.price),  # Decimal para string (JSON-safe)
                'stock': product.stock,
            }
            # Adiciona timestamps se disponíveis
            if timestamps:
                data.update(timestamps)
            return data
        
        # Se já for dicionário, usa método padrão
        if isinstance(instance, dict):
            return super().to_representation(instance)
        
        # É uma entidade Product (dataclass) - verifica se tem atributos esperados
        if hasattr(instance, 'id') and hasattr(instance, 'name'):
            data = {
                'id': instance.id,
                'name': instance.name,
                'description': instance.description,
                'price': str(instance.price),  # Decimal para string (JSON-safe)
                'stock': instance.stock,
            }
            # Timestamps são opcionais (não estão na entidade de domínio)
            return data
        
        # Fallback: usa método padrão do serializer
        return super().to_representation(instance)
    
    def validate_name(self, value):
        """Validação de formato (não regra de negócio)"""
        if not value or not value.strip():
            raise serializers.ValidationError("Nome não pode ser vazio")
        return value.strip()
    
    def validate_description(self, value):
        """Validação de formato (não regra de negócio)"""
        if not value or not value.strip():
            raise serializers.ValidationError("Descrição não pode ser vazia")
        return value.strip()


class ProductUpdateSerializer(serializers.Serializer):
    """
    Serializer para atualização parcial (PATCH).
    Todos os campos são opcionais.
    """
    name = serializers.CharField(max_length=100, required=False)
    description = serializers.CharField(max_length=500, required=False)
    price = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        required=False,
        min_value=Decimal('0.01')
    )
    stock = serializers.IntegerField(required=False, min_value=0)
    
    def validate_name(self, value):
        if value and not value.strip():
            raise serializers.ValidationError("Nome não pode ser vazio")
        return value.strip() if value else value
    
    def validate_description(self, value):
        if value and not value.strip():
            raise serializers.ValidationError("Descrição não pode ser vazia")
        return value.strip() if value else value

