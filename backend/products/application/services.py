"""
Application Services - Casos de uso e orquestração
Contém a lógica de aplicação, mas não regras de negócio (que ficam no domain)
"""
import structlog
from typing import List, Optional
from decimal import Decimal

from products.domain.entities import Product
from products.domain.repositories import ProductRepositoryInterface
from products.application.exceptions import ProductNotFoundError, BusinessRuleViolationError

logger = structlog.get_logger(__name__)


class ProductService:
    """
    Service Layer - Orquestra casos de uso
    Depende de abstrações (ProductRepositoryInterface), não de implementações concretas
    """
    
    def __init__(self, repository: ProductRepositoryInterface):
        """
        Dependency Injection - recebe o repositório via construtor
        Seguindo DIP (Dependency Inversion Principle)
        """
        self.repository = repository
    
    def create_product(
        self,
        name: str,
        description: str,
        price: Decimal,
        stock: int
    ) -> Product:
        """
        Caso de uso: Criar produto
        Validações de negócio são feitas na entidade Product
        """
        logger.info(
            "product_create_attempt",
            name=name,
            price=str(price),
            stock=stock
        )
        try:
            product = Product(
                id=None,
                name=name,
                description=description,
                price=price,
                stock=stock
            )
            created_product = self.repository.create(product)
            logger.info(
                "product_created",
                product_id=created_product.id,
                name=created_product.name
            )
            return created_product
        except ValueError as e:
            logger.warning(
                "product_create_validation_error",
                error=str(e),
                name=name
            )
            raise BusinessRuleViolationError(str(e))
        except Exception as e:
            logger.error(
                "product_create_error",
                error=str(e),
                name=name,
                exc_info=True
            )
            raise
    
    def get_product(self, product_id: int) -> Product:
        """
        Caso de uso: Buscar produto por ID
        """
        logger.debug("product_get_attempt", product_id=product_id)
        product = self.repository.get_by_id(product_id)
        if not product:
            logger.warning("product_not_found", product_id=product_id)
            raise ProductNotFoundError(product_id)
        logger.debug("product_found", product_id=product_id, name=product.name)
        return product
    
    def list_products(self) -> List[Product]:
        """
        Caso de uso: Listar todos os produtos
        
        Performance: 
        - Query otimizada com índices no banco
        - Considerar paginação para grandes volumes
        """
        logger.debug("product_list_attempt")
        products = self.repository.get_all()
        logger.info("product_list_success", count=len(products))
        return products
    
    def update_product(
        self,
        product_id: int,
        name: Optional[str] = None,
        description: Optional[str] = None,
        price: Optional[Decimal] = None,
        stock: Optional[int] = None
    ) -> Product:
        """
        Caso de uso: Atualizar produto
        Permite atualização parcial
        """
        logger.info(
            "product_update_attempt",
            product_id=product_id,
            fields_to_update={
                'name': name is not None,
                'description': description is not None,
                'price': price is not None,
                'stock': stock is not None
            }
        )
        product = self.get_product(product_id)
        
        # Atualiza apenas campos fornecidos
        if name is not None:
            product.name = name
        if description is not None:
            product.description = description
        if price is not None:
            product.price = price
        if stock is not None:
            product.stock = stock
        
        # Revalida a entidade após atualizações
        try:
            product.__post_init__()
            updated_product = self.repository.update(product)
            logger.info(
                "product_updated",
                product_id=product_id,
                name=updated_product.name
            )
            return updated_product
        except ValueError as e:
            logger.warning(
                "product_update_validation_error",
                product_id=product_id,
                error=str(e)
            )
            raise BusinessRuleViolationError(str(e))
        except Exception as e:
            logger.error(
                "product_update_error",
                product_id=product_id,
                error=str(e),
                exc_info=True
            )
            raise
    
    def delete_product(self, product_id: int) -> bool:
        """
        Caso de uso: Deletar produto
        """
        logger.info("product_delete_attempt", product_id=product_id)
        if not self.repository.exists(product_id):
            logger.warning("product_not_found_for_delete", product_id=product_id)
            raise ProductNotFoundError(product_id)
        result = self.repository.delete(product_id)
        logger.info("product_deleted", product_id=product_id)
        return result
    

