# Script para iniciar el backend Python en Windows

Write-Host "🐍 Iniciando backend Python FastAPI..." -ForegroundColor Cyan

Set-Location backend

# Crear entorno virtual si no existe
if (-not (Test-Path "venv")) {
    Write-Host "Creando entorno virtual..." -ForegroundColor Yellow
    python -m venv venv
}

# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Instalar dependencias
Write-Host "Instalando dependencias..." -ForegroundColor Yellow
pip install -r requirements.txt

# Copiar .env.example a .env si no existe
if (-not (Test-Path ".env")) {
    Write-Host "Creando archivo .env..." -ForegroundColor Yellow
    Copy-Item .env.example .env
    Write-Host "⚠️  Por favor, configura tu GEMINI_API_KEY en backend/.env" -ForegroundColor Red
}

# Iniciar servidor
Write-Host "🚀 Iniciando servidor FastAPI en http://localhost:8000" -ForegroundColor Green
python main.py
