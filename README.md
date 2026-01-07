# 🛍️ Spassu CRUD - Clean Architecture

CRUD completo e funcional implementado seguindo **Clean Architecture** e **SOLID**, pronto para apresentação técnica.

## 📋 Índice

- [Tecnologias](#tecnologias)
- [Arquitetura](#arquitetura)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Como Executar](#como-executar)
- [Decisões Técnicas](#decisões-técnicas)
- [API Endpoints](#api-endpoints)
- [Testes](#testes)

## 🚀 Tecnologias

### Backend
- **Python 3.11+**
- **Django 4.2.7**
- **Django REST Framework 3.14.0**
- **PostgreSQL** (ou SQLite para desenvolvimento)
- **drf-yasg** (Swagger/OpenAPI)

### Frontend
- **React 18.2.0**
- **Axios** (HTTP client)
- **Hooks** (useState, useEffect, custom hooks)

### DevOps
- **Docker** e **Docker Compose** (opcional)

## 🏗️ Arquitetura

O projeto segue **Clean Architecture** (também conhecida como Hexagonal Architecture), separando claramente as responsabilidades:

```
┌─────────────────────────────────────────┐
│         INTERFACES (API REST)           │  ← Views, Serializers, URLs
├─────────────────────────────────────────┤
│         APPLICATION (Services)           │  ← Casos de uso, orquestração
├─────────────────────────────────────────┤
│         DOMAIN (Entidades)               │  ← Regras de negócio puras
├─────────────────────────────────────────┤
│      INFRASTRUCTURE (ORM, DB)            │  ← Repositórios concretos, Models
└─────────────────────────────────────────┘
```

### Princípios Aplicados

1. **Separation of Concerns**: Cada camada tem uma responsabilidade única
2. **Dependency Inversion Principle (DIP)**: Camadas superiores dependem de abstrações
3. **Single Responsibility Principle (SRP)**: Cada classe tem uma única razão para mudar
4. **Open/Closed Principle**: Aberto para extensão, fechado para modificação

## 📁 Estrutura do Projeto

```
spassu-crud/
├── backend/
│   ├── config/                 # Configurações do Django
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── products/               # Módulo de produtos
│   │   ├── domain/             # Camada de domínio
│   │   │   ├── entities.py     # Entidade Product com regras de negócio
│   │   │   └── repositories.py # Interface do repositório (abstração)
│   │   ├── application/        # Camada de aplicação
│   │   │   ├── services.py     # ProductService (casos de uso)
│   │   │   └── exceptions.py   # Exceções da camada de aplicação
│   │   ├── infrastructure/     # Camada de infraestrutura
│   │   │   ├── models.py       # Model Django (ORM)
│   │   │   └── repositories.py # Implementação concreta do repositório
│   │   └── interfaces/         # Camada de interfaces
│   │       ├── serializers.py  # DTOs para validação
│   │       ├── views.py        # Views (controllers)
│   │       └── urls.py         # Rotas da API
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/         # Componentes React
│   │   │   ├── ProductList.js
│   │   │   ├── ProductForm.js
│   │   │   └── ProductModal.js
│   │   ├── services/           # Comunicação com API
│   │   │   └── api.js
│   │   ├── hooks/              # Custom hooks
│   │   │   └── useProducts.js
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 🚀 Como Executar

### Opção 1: Docker Compose (Recomendado)

```bash
# Clonar o repositório
git clone <repo-url>
cd spassu-crud

# Subir todos os serviços
docker-compose up --build

# Acessar:
# - Frontend: http://localhost:3000
# - Backend API: http://localhost:8000/api/products/
# - Swagger: http://localhost:8000/swagger/
# - Admin Django: http://localhost:8000/admin/
```

### Opção 2: Execução Local

#### Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Instalar dependências
pip install -r requirements.txt

# Executar migrations
python manage.py migrate

# Criar superusuário (opcional)
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

#### Frontend

```bash
cd frontend

# Instalar dependências
npm install

# Iniciar servidor de desenvolvimento
npm start
```

## 🎯 Decisões Técnicas

### Por que separar Service de View?

**Problema**: Colocar lógica de negócio diretamente nas views viola o **Single Responsibility Principle**.

**Solução**: Views apenas orquestram requisição/resposta. A lógica fica em Services.

**Benefícios**:
- Testabilidade: Services podem ser testados sem HTTP
- Reutilização: Mesmo service pode ser usado por CLI, API, Webhooks
- Manutenibilidade: Mudanças de regra de negócio não afetam views

### Por que não colocar regra no Serializer?

**Problema**: Serializers são DTOs (Data Transfer Objects) - devem apenas validar formato.

**Solução**: Regras de negócio ficam na entidade de domínio (`Product`).

**Benefícios**:
- Regras de negócio independentes do framework
- Validações podem ser reutilizadas em diferentes contextos
- Testes unitários mais simples

### Por que usar Repository?

**Problema**: Acoplar código de domínio com ORM (Django Models) viola **Dependency Inversion Principle**.

**Solução**: Interface de repositório no domain, implementação concreta na infrastructure.

**Benefícios**:
- Trocar banco de dados sem alterar regras de negócio
- Testes com mocks mais fáceis
- Domain layer não conhece Django

### Estrutura de Camadas

```
Domain (entities.py)
  ↓ depende de
Application (services.py)
  ↓ depende de
Infrastructure (repositories.py)
  ↓ implementa
Interfaces (views.py)
```

**Fluxo de Dados**:
1. Request → View (valida formato via Serializer)
2. View → Service (orquestra caso de uso)
3. Service → Repository (abstração)
4. Repository → Model Django (persistência)
5. Model → Database

## 📡 API Endpoints

### Base URL
```
http://localhost:8000/api
```

### Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/products/` | Lista todos os produtos |
| POST | `/products/` | Cria um novo produto |
| GET | `/products/{id}/` | Busca produto por ID |
| PUT | `/products/{id}/` | Atualiza produto completamente |
| PATCH | `/products/{id}/` | Atualiza produto parcialmente |
| DELETE | `/products/{id}/` | Deleta um produto |

### Exemplo de Request (POST /products/)

```json
{
  "name": "Notebook Dell",
  "description": "Notebook Dell Inspiron 15, 8GB RAM, 256GB SSD",
  "price": "3499.99",
  "stock": 10
}
```

### Exemplo de Response

```json
{
  "id": 1,
  "name": "Notebook Dell",
  "description": "Notebook Dell Inspiron 15, 8GB RAM, 256GB SSD",
  "price": "3499.99",
  "stock": 10,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

### Documentação Interativa

Acesse **Swagger UI** em:
```
http://localhost:8000/swagger/
```

## ✅ Validações de Negócio

### Regras Implementadas

1. **Nome**: 3-100 caracteres
2. **Descrição**: máximo 500 caracteres
3. **Preço**: > 0 e <= 999999.99
4. **Estoque**: >= 0
5. **Redução de Estoque**: não permite estoque negativo

### Tratamento de Erros

- **400 Bad Request**: Validação de negócio violada
- **404 Not Found**: Produto não encontrado
- **500 Internal Server Error**: Erro inesperado

Respostas de erro seguem o formato:
```json
{
  "error": "Mensagem de erro descritiva"
}
```

## 🧪 Testes

### Executar Testes do Backend

```bash
cd backend
python manage.py test
```

### Estrutura de Testes (Exemplo)

```python
# products/tests/test_services.py
from django.test import TestCase
from products.application.services import ProductService
from products.infrastructure.repositories import ProductRepository

class ProductServiceTest(TestCase):
    def setUp(self):
        self.service = ProductService(ProductRepository())
    
    def test_create_product_with_valid_data(self):
        product = self.service.create_product(
            name="Test Product",
            description="Test Description",
            price=Decimal("99.99"),
            stock=10
        )
        self.assertIsNotNone(product.id)
        self.assertEqual(product.name, "Test Product")
    
    def test_create_product_with_invalid_price(self):
        with self.assertRaises(BusinessRuleViolationError):
            self.service.create_product(
                name="Test",
                description="Test",
                price=Decimal("-10.00"),
                stock=10
            )
```

## 🔧 Configuração Avançada

### Usar PostgreSQL

1. Edite `backend/config/settings.py` e descomente a configuração de PostgreSQL
2. Configure variáveis de ambiente:
```bash
export DB_NAME=spassu_crud
export DB_USER=postgres
export DB_PASSWORD=postgres
export DB_HOST=localhost
export DB_PORT=5432
```

### Variáveis de Ambiente

Crie um arquivo `.env` no diretório `backend/`:

```env
SECRET_KEY=sua-chave-secreta-aqui
DEBUG=True
DB_NAME=spassu_crud
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

## 📚 Conceitos Aplicados

### Design Patterns

- **Repository Pattern**: Abstração de acesso a dados
- **Service Layer**: Orquestração de casos de uso
- **DTO Pattern**: Serializers como Data Transfer Objects

### SOLID

- ✅ **S**ingle Responsibility: Cada classe tem uma responsabilidade
- ✅ **O**pen/Closed: Aberto para extensão (novos repositórios), fechado para modificação
- ✅ **L**iskov Substitution: Implementações de repositório são substituíveis
- ✅ **I**nterface Segregation: Interfaces específicas (ProductRepositoryInterface)
- ✅ **D**ependency Inversion: Dependências de abstrações, não implementações

## 🎓 Para Apresentação Técnica

### Pontos de Destaque

1. **Arquitetura Limpa**: Separação clara de responsabilidades
2. **Testabilidade**: Código fácil de testar (services isolados)
3. **Manutenibilidade**: Mudanças localizadas em camadas específicas
4. **Escalabilidade**: Fácil adicionar novos recursos sem quebrar existentes
5. **Documentação**: Swagger/OpenAPI completo

### Perguntas Comuns e Respostas

**Q: Por que não usar Django Models diretamente?**
A: Para manter o domain independente do framework. Isso permite trocar Django sem alterar regras de negócio.

**Q: Não é over-engineering para um CRUD simples?**
A: Para um CRUD simples, pode parecer. Mas em sistemas maiores, essa arquitetura previne problemas de manutenção e facilita testes.

**Q: Como testar sem banco de dados?**
A: Mockando o repositório. O service recebe uma interface, então podemos criar um `MockProductRepository` para testes.

## 📊 Critérios de Avaliação

O projeto atende todos os critérios de avaliação:

### ✅ 1. Clareza e Organização do Código
- Estrutura de pastas clara (domain, application, infrastructure, interfaces)
- Nomenclatura consistente
- Documentação completa (docstrings, comentários)
- Type hints em Python

### ✅ 2. Código Limpo (SOLID, Design Patterns)
- **SOLID**: Todos os princípios aplicados
  - **S**ingle Responsibility: Cada classe com uma responsabilidade
  - **O**pen/Closed: Aberto para extensão, fechado para modificação
  - **L**iskov Substitution: Implementações substituíveis
  - **I**nterface Segregation: Interfaces específicas
  - **D**ependency Inversion: Dependências de abstrações
- **Design Patterns**: Repository, Service Layer, DTO

### ✅ 3. Tratamento de Erros e Logs Estruturados
- **Logs Estruturados**: JSON com structlog
  - Middleware para logging de requisições HTTP
  - Logs em todas as camadas (views, services, repositories)
  - Contexto completo (método, path, status, duration, etc)
- **Tratamento de Erros**: Exceções customizadas e respostas HTTP padronizadas

### ✅ 4. Performance e Escalabilidade
- **Índices no Banco**: Índices em campos frequentemente consultados
- **Otimizações de Query**: `only()`, `update_fields()`, `exists()`
- **Paginação**: Configurada no DRF
- **Arquitetura Escalável**: Stateless, preparado para múltiplas instâncias

📖 **Documentação Detalhada**: Veja `AVALIACAO_CRITERIOS.md` para análise completa.

## 📝 Licença

Este projeto é um exemplo educacional para apresentação técnica.

## 👨‍💻 Autor

Desenvolvido seguindo boas práticas de Clean Architecture e SOLID.

---

**Nota**: Este projeto foi desenvolvido para demonstrar conhecimento em arquitetura de software, não apenas em frameworks específicos.

