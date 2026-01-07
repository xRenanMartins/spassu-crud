#!/bin/bash
# Script para inicializar o backend rapidamente

echo "🚀 Iniciando backend..."

# Criar ambiente virtual se não existir
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativar ambiente virtual
source venv/bin/activate

# Instalar dependências
echo "📥 Instalando dependências..."
pip install -r requirements.txt

# Executar migrations
echo "🗄️  Executando migrations..."
python manage.py migrate

# Criar superusuário (opcional)
echo "👤 Criar superusuário? (s/n)"
read -r response
if [[ "$response" =~ ^([sS][iI][mM]|[sS])$ ]]; then
    python manage.py createsuperuser
fi

# Iniciar servidor
echo "✅ Iniciando servidor Django..."
python manage.py runserver



