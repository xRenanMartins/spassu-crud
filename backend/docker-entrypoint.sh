#!/bin/bash
set -e

echo "🚀 Iniciando backend Django..."

# Aguardar PostgreSQL estar pronto
echo "⏳ Aguardando PostgreSQL estar disponível..."
max_attempts=30
attempt=0

until pg_isready -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER" || [ $attempt -ge $max_attempts ]; do
  attempt=$((attempt + 1))
  echo "Tentativa $attempt/$max_attempts: PostgreSQL não está pronto ainda. Aguardando..."
  sleep 2
done

if [ $attempt -ge $max_attempts ]; then
  echo "❌ Erro: PostgreSQL não ficou disponível após $max_attempts tentativas"
  exit 1
fi

echo "✅ PostgreSQL está pronto!"

# Criar migrations se não existirem
echo "📦 Verificando migrations..."
python manage.py makemigrations --noinput || echo "⚠️  Nenhuma migration nova para criar"

# Executar migrations
echo "📦 Executando migrations..."
python manage.py migrate --noinput

# Criar superusuário se não existir (opcional)
# python manage.py createsuperuser --noinput || true

# Coletar arquivos estáticos (se necessário)
# python manage.py collectstatic --noinput || true

# Iniciar servidor Django
echo "✅ Iniciando servidor Django na porta 8000..."
exec python manage.py runserver 0.0.0.0:8000

