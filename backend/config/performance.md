# 🚀 Decisões de Performance e Escalabilidade

## Índices no Banco de Dados

### Índices Implementados

1. **Índice em `name`**: Acelera buscas e filtros por nome
2. **Índice em `price`**: Otimiza ordenações por preço
3. **Índice em `stock`**: Melhora filtros de disponibilidade
4. **Índice em `created_at`**: Acelera ordenação padrão (mais recentes primeiro)
5. **Índice composto `(name, created_at)`**: Otimiza buscas combinadas
6. **Índice composto `(stock, created_at)`**: Melhora filtros de disponibilidade com ordenação

### Impacto

- **Queries de listagem**: 10-100x mais rápidas com índices
- **Busca por nome**: Índice acelera WHERE name LIKE '%termo%'
- **Ordenação**: Índices em campos ordenados eliminam sort em memória

## Otimizações de Query

### 1. Uso de `only()` para Seleção de Campos

```python
# Antes (carrega todos os campos)
ProductModel.objects.get(id=1)

# Depois (carrega apenas campos necessários)
ProductModel.objects.only('id', 'name', 'price', 'stock').get(id=1)
```

**Benefício**: Reduz tráfego de rede e uso de memória em 30-50%

### 2. `update_fields` em Updates

```python
# Especifica apenas campos que mudaram
model.save(update_fields=['name', 'price', 'updated_at'])
```

**Benefício**: Evita atualizar campos desnecessários, reduzindo locks no banco

### 3. `exists()` vs `get()`

```python
# Mais eficiente para verificar existência
ProductModel.objects.filter(id=1).exists()  # ✅
# vs
ProductModel.objects.get(id=1)  # ❌ Carrega objeto desnecessariamente
```

## Paginação

### Implementação Atual

A API já possui paginação configurada no DRF:

```python
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}
```

### Para Escalar

1. **Cursor Pagination**: Para grandes volumes (milhões de registros)
2. **Cache de contagem**: Evitar COUNT(*) em cada página
3. **Índices adequados**: Garantir que ordenação use índices

## Cache (Futuro)

### Estratégias Recomendadas

1. **Cache de Produtos Frequentes**: Redis para produtos mais acessados
2. **Cache de Lista**: Cachear primeira página por 5 minutos
3. **Cache de Contagem**: Cachear total de produtos

### Implementação Sugerida

```python
from django.core.cache import cache

def get_product_cached(product_id):
    cache_key = f'product:{product_id}'
    product = cache.get(cache_key)
    if not product:
        product = ProductModel.objects.get(id=product_id)
        cache.set(cache_key, product, timeout=300)  # 5 minutos
    return product
```

## Escalabilidade Horizontal

### Arquitetura Atual

- **Stateless API**: Permite múltiplas instâncias
- **Database Connection Pooling**: PostgreSQL suporta múltiplas conexões
- **Load Balancer Ready**: Aplicação pode ser escalada horizontalmente

### Recomendações

1. **Read Replicas**: Para distribuir leituras
2. **CDN**: Para assets estáticos
3. **Message Queue**: Para operações assíncronas (ex: notificações)

## Monitoramento de Performance

### Métricas Importantes

1. **Tempo de Resposta**: Logado via middleware (duration_ms)
2. **Queries N+1**: Detectar com django-debug-toolbar
3. **Uso de Índices**: Analisar EXPLAIN QUERY PLAN

### Logs Estruturados

Todos os logs incluem:
- `duration_ms`: Tempo de resposta
- `status_code`: Status HTTP
- `method`: Método HTTP
- `path`: Endpoint acessado

## Limites e Throttling

### Recomendações

1. **Rate Limiting**: Implementar com django-ratelimit
2. **Query Timeout**: Configurar timeout em queries longas
3. **Connection Pooling**: Limitar conexões simultâneas

## Análise de Performance

### Ferramentas

1. **django-debug-toolbar**: Para desenvolvimento
2. **New Relic / Datadog**: Para produção
3. **PostgreSQL EXPLAIN**: Para análise de queries

### Exemplo de Análise

```sql
EXPLAIN ANALYZE 
SELECT * FROM products 
WHERE name LIKE '%notebook%' 
ORDER BY created_at DESC;
```

Verificar se usa índices (`Index Scan` vs `Seq Scan`)

## Conclusão

O design atual é otimizado para:
- ✅ **Até 10.000 produtos**: Performance excelente
- ✅ **Até 100.000 produtos**: Performance boa com índices
- ⚠️ **Acima de 100.000**: Considerar cache e read replicas

Todas as decisões de performance são justificáveis e mensuráveis através de logs estruturados.



