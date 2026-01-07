@echo off
REM Script para inicializar o backend rapidamente (Windows)

echo 🚀 Iniciando backend...

REM Criar ambiente virtual se não existir
if not exist "venv" (
    echo 📦 Criando ambiente virtual...
    python -m venv venv
)

REM Ativar ambiente virtual
call venv\Scripts\activate.bat

REM Instalar dependências
echo 📥 Instalando dependências...
pip install -r requirements.txt

REM Executar migrations
echo 🗄️  Executando migrations...
python manage.py migrate

REM Iniciar servidor
echo ✅ Iniciando servidor Django...
python manage.py runserver

pause



