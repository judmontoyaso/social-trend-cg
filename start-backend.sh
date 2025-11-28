#!/bin/bash

# Script para iniciar el backend Python

echo "🐍 Iniciando backend Python FastAPI..."

cd backend

# Crear entorno virtual si no existe
if [ ! -d "venv" ]; then
    echo "Creando entorno virtual..."
    python -m venv venv
fi

# Activar entorno virtual
source venv/bin/activate

# Instalar dependencias
echo "Instalando dependencias..."
pip install -r requirements.txt

# Copiar .env.example a .env si no existe
if [ ! -f ".env" ]; then
    echo "Creando archivo .env..."
    cp .env.example .env
    echo "⚠️  Por favor, configura tu GEMINI_API_KEY en backend/.env"
fi

# Iniciar servidor
echo "🚀 Iniciando servidor FastAPI en http://localhost:8000"
python main.py
