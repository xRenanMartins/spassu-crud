"""
Testes unitários para ProductService
Demonstra como testar a camada de aplicação isoladamente
"""
from decimal import Decimal
from django.test import TestCase

from products.application.services import ProductService
from products.application.exceptions import ProductNotFoundError, BusinessRuleViolationError
from products.infrastructure.repositories import ProductRepository


class ProductServiceTest(TestCase):
    """Testes para ProductService"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.service = ProductService(ProductRepository())
    
    def test_create_product_with_valid_data(self):
        """Testa criação de produto com dados válidos"""
        product = self.service.create_product(
            name="Notebook Dell",
            description="Notebook Dell Inspiron 15",
            price=Decimal("3499.99"),
            stock=10
        )
        
        self.assertIsNotNone(product.id)
        self.assertEqual(product.name, "Notebook Dell")
        self.assertEqual(product.price, Decimal("3499.99"))
        self.assertEqual(product.stock, 10)
    
    def test_create_product_with_invalid_price(self):
        """Testa criação com preço inválido (regra de negócio)"""
        with self.assertRaises(BusinessRuleViolationError) as context:
            self.service.create_product(
                name="Produto Teste",
                description="Descrição teste",
                price=Decimal("-10.00"),
                stock=10
            )
        
        self.assertIn("Preço", str(context.exception))
    
    def test_create_product_with_invalid_name(self):
        """Testa criação com nome muito curto (regra de negócio)"""
        with self.assertRaises(BusinessRuleViolationError) as context:
            self.service.create_product(
                name="AB",  # Menos de 3 caracteres
                description="Descrição teste",
                price=Decimal("99.99"),
                stock=10
            )
        
        self.assertIn("Nome", str(context.exception))
    
    def test_get_product_not_found(self):
        """Testa busca de produto inexistente"""
        with self.assertRaises(ProductNotFoundError) as context:
            self.service.get_product(99999)
        
        self.assertEqual(context.exception.product_id, 99999)
    
    def test_update_product(self):
        """Testa atualização de produto"""
        # Cria produto
        product = self.service.create_product(
            name="Produto Original",
            description="Descrição original",
            price=Decimal("100.00"),
            stock=5
        )
        
        # Atualiza
        updated = self.service.update_product(
            product.id,
            name="Produto Atualizado",
            price=Decimal("150.00")
        )
        
        self.assertEqual(updated.name, "Produto Atualizado")
        self.assertEqual(updated.price, Decimal("150.00"))
        self.assertEqual(updated.stock, 5)  # Não alterado
    
    def test_delete_product(self):
        """Testa deleção de produto"""
        # Cria produto
        product = self.service.create_product(
            name="Produto para Deletar",
            description="Descrição",
            price=Decimal("50.00"),
            stock=5
        )
        
        # Deleta
        result = self.service.delete_product(product.id)
        self.assertTrue(result)
        
        # Verifica que não existe mais
        with self.assertRaises(ProductNotFoundError):
            self.service.get_product(product.id)


