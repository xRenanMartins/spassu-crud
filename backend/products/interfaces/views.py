"""
Interfaces Layer - Views (Controllers)
Apenas orquestram requisição e resposta, delegando lógica para services
"""
import structlog
from django.conf import settings
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from products.application.services import ProductService
from products.application.exceptions import ProductNotFoundError, BusinessRuleViolationError
from products.infrastructure.repositories import ProductRepository
from products.interfaces.serializers import (
    ProductSerializer,
    ProductUpdateSerializer
)

logger = structlog.get_logger(__name__)
DEBUG = settings.DEBUG

# Inicializa o service com o repositório concreto
# Em produção, usar injeção de dependência (ex: django-extensions ou manual)
_product_service = ProductService(ProductRepository())


@swagger_auto_schema(
    method='post',
    request_body=ProductSerializer,
    responses={
        201: ProductSerializer,
        400: 'Erro de validação'
    },
    operation_description="Cria um novo produto"
)
@swagger_auto_schema(
    method='get',
    responses={200: ProductSerializer(many=True)},
    operation_description="Lista todos os produtos"
)
@api_view(['GET', 'POST'])
def product_list_create(request):
    """
    Lista todos os produtos (GET) ou cria um novo produto (POST).
    View apenas orquestra - lógica está no service.
    """
    if request.method == 'GET':
        try:
            products = _product_service.list_products()
            serializer = ProductSerializer(products, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.error(
                "unexpected_error",
                endpoint="product_list_create",
                method=request.method,
                error=str(e),
                exc_info=True
            )
            # Em modo DEBUG, mostra o erro real para facilitar desenvolvimento
            error_message = str(e) if DEBUG else 'Erro interno do servidor. Tente novamente mais tarde.'
            return Response(
                {'error': error_message},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            product = _product_service.create_product(
                name=serializer.validated_data['name'],
                description=serializer.validated_data['description'],
                price=serializer.validated_data['price'],
                stock=serializer.validated_data['stock']
            )
            response_serializer = ProductSerializer(product)
            return Response(
                response_serializer.data,
                status=status.HTTP_201_CREATED
            )
        except BusinessRuleViolationError as e:
            return Response(
                {'error': e.message},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            logger.error(
                "unexpected_error",
                endpoint="product_list_create",
                method=request.method,
                error=str(e),
                exc_info=True
            )
            # Em modo DEBUG, mostra o erro real para facilitar desenvolvimento
            error_message = str(e) if DEBUG else 'Erro interno do servidor. Tente novamente mais tarde.'
            return Response(
                {'error': error_message},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


@swagger_auto_schema(
    method='get',
    responses={
        200: ProductSerializer,
        404: 'Produto não encontrado'
    },
    operation_description="Busca um produto por ID"
)
@swagger_auto_schema(
    method='put',
    request_body=ProductSerializer,
    responses={
        200: ProductSerializer,
        400: 'Erro de validação',
        404: 'Produto não encontrado'
    },
    operation_description="Atualiza um produto completamente"
)
@swagger_auto_schema(
    method='patch',
    request_body=ProductUpdateSerializer,
    responses={
        200: ProductSerializer,
        400: 'Erro de validação',
        404: 'Produto não encontrado'
    },
    operation_description="Atualiza um produto parcialmente"
)
@swagger_auto_schema(
    method='delete',
    responses={
        204: 'Produto deletado com sucesso',
        404: 'Produto não encontrado'
    },
    operation_description="Deleta um produto"
)
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def product_detail(request, pk):
    """
    Operações CRUD em um produto específico.
    View apenas orquestra - lógica está no service.
    """
    if request.method == 'GET':
        try:
            product = _product_service.get_product(pk)
            serializer = ProductSerializer(product)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ProductNotFoundError as e:
            return Response(
                {'error': e.message},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            logger.error(
                "unexpected_error",
                endpoint="product_list_create",
                method=request.method,
                error=str(e),
                exc_info=True
            )
            # Em modo DEBUG, mostra o erro real para facilitar desenvolvimento
            error_message = str(e) if DEBUG else 'Erro interno do servidor. Tente novamente mais tarde.'
            return Response(
                {'error': error_message},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'PUT':
        serializer = ProductSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            product = _product_service.update_product(
                product_id=pk,
                name=serializer.validated_data['name'],
                description=serializer.validated_data['description'],
                price=serializer.validated_data['price'],
                stock=serializer.validated_data['stock']
            )
            response_serializer = ProductSerializer(product)
            return Response(response_serializer.data, status=status.HTTP_200_OK)
        except ProductNotFoundError as e:
            return Response(
                {'error': e.message},
                status=status.HTTP_404_NOT_FOUND
            )
        except BusinessRuleViolationError as e:
            return Response(
                {'error': e.message},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            logger.error(
                "unexpected_error",
                endpoint="product_list_create",
                method=request.method,
                error=str(e),
                exc_info=True
            )
            # Em modo DEBUG, mostra o erro real para facilitar desenvolvimento
            error_message = str(e) if DEBUG else 'Erro interno do servidor. Tente novamente mais tarde.'
            return Response(
                {'error': error_message},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'PATCH':
        serializer = ProductUpdateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            product = _product_service.update_product(
                product_id=pk,
                **serializer.validated_data
            )
            response_serializer = ProductSerializer(product)
            return Response(response_serializer.data, status=status.HTTP_200_OK)
        except ProductNotFoundError as e:
            return Response(
                {'error': e.message},
                status=status.HTTP_404_NOT_FOUND
            )
        except BusinessRuleViolationError as e:
            return Response(
                {'error': e.message},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            logger.error(
                "unexpected_error",
                endpoint="product_list_create",
                method=request.method,
                error=str(e),
                exc_info=True
            )
            # Em modo DEBUG, mostra o erro real para facilitar desenvolvimento
            error_message = str(e) if DEBUG else 'Erro interno do servidor. Tente novamente mais tarde.'
            return Response(
                {'error': error_message},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'DELETE':
        try:
            _product_service.delete_product(pk)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ProductNotFoundError as e:
            return Response(
                {'error': e.message},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            logger.error(
                "unexpected_error",
                endpoint="product_list_create",
                method=request.method,
                error=str(e),
                exc_info=True
            )
            # Em modo DEBUG, mostra o erro real para facilitar desenvolvimento
            error_message = str(e) if DEBUG else 'Erro interno do servidor. Tente novamente mais tarde.'
            return Response(
                {'error': error_message},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )



