# 🚀 Guia Rápido de Início

## Execução Rápida (Docker)

```bash
# 1. Subir todos os serviços
docker-compose up --build

# 2. Acessar:
# - Frontend: http://localhost:3000
# - API: http://localhost:8000/api/products/
# - Swagger: http://localhost:8000/swagger/
```

## Execução Local (Sem Docker)

### Backend

```bash
cd backend

# Windows
run.bat

# Linux/Mac
chmod +x run.sh
./run.sh

# Ou manualmente:
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm start
```

## Testar a API

### Criar Produto (POST)

```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Notebook Dell",
    "description": "Notebook Dell Inspiron 15, 8GB RAM",
    "price": "3499.99",
    "stock": 10
  }'
```

### Listar Produtos (GET)

```bash
curl http://localhost:8000/api/products/
```

### Buscar Produto (GET)

```bash
curl http://localhost:8000/api/products/1/
```

### Atualizar Produto (PATCH)

```bash
curl -X PATCH http://localhost:8000/api/products/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "price": "3299.99",
    "stock": 8
  }'
```

### Deletar Produto (DELETE)

```bash
curl -X DELETE http://localhost:8000/api/products/1/
```

## Executar Testes

```bash
cd backend
python manage.py test
```

## Estrutura de Arquivos Importantes

```
backend/
├── products/
│   ├── domain/          # Regras de negócio
│   ├── application/     # Casos de uso
│   ├── infrastructure/  # ORM, DB
│   └── interfaces/      # API REST
└── config/              # Configurações Django

frontend/
├── src/
│   ├── components/      # Componentes React
│   ├── services/        # API client
│   └── hooks/           # Custom hooks
```

## Próximos Passos

1. Acesse o Swagger em http://localhost:8000/swagger/ para ver a documentação interativa
2. Explore o código seguindo a arquitetura Clean Architecture
3. Leia o README.md completo para entender as decisões técnicas


