#!/usr/bin/env bash
# ==============================================
# 🚀 Script de Setup - Digitalizador Boilerplate
# ==============================================

echo ""
echo "🔧 Iniciando setup do projeto Django..."
echo ""

# Verifica se Python está instalado
if ! command -v python &> /dev/null; then
    echo "❌ Python não encontrado. Instale o Python 3.12+ antes de continuar."
    exit 1
fi

# Cria e ativa virtualenv (Linux/Mac)
if [ ! -d ".venv" ]; then
    echo "🐍 Criando ambiente virtual..."
    python -m venv .venv
fi
source .venv/bin/activate

# Instala dependências
echo ""
echo "📦 Instalando dependências..."
pip install -U pip
pip install -r requirements.txt

# Migrações iniciais
echo ""
echo "🗃️ Aplicando migrações..."
python manage.py migrate

# Carregamento de fixtures (caso existam)
echo ""
echo "🏙️ Carregando fixtures de localização..."
if [ -d "locations/fixtures" ]; then
    python manage.py loaddata locations/fixtures/countries.json 2>/dev/null || true
    python manage.py loaddata locations/fixtures/states.json 2>/dev/null || true
    python manage.py loaddata locations/fixtures/cities.json 2>/dev/null || true
fi

# Criação opcional de superusuário
read -p "👤 Deseja criar um superusuário agora? (s/n): " criar_super
if [[ "$criar_super" == "s" || "$criar_super" == "S" ]]; then
    python manage.py createsuperuser
fi

echo ""
echo "✅ Setup concluído com sucesso!"
echo "👉 Execute o servidor com: python manage.py runserver"
echo ""
