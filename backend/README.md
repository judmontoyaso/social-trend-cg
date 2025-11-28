# Backend Python FastAPI

Este directorio contiene el backend de la aplicación usando FastAPI.

## Estructura

```
backend/
├── generator/          # Módulo de generación de contenido con Gemini AI
├── scraper/           # Módulo de web scraping de tendencias
├── main.py            # API principal FastAPI
├── requirements.txt   # Dependencias Python
├── .env.example       # Template de variables de entorno
└── README.md          # Esta documentación
```

## Instalación

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows)
venv\Scripts\activate

# Activar entorno virtual (Linux/Mac)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tu API key de Gemini
```

## Ejecución

```bash
python main.py
```

El servidor estará disponible en http://localhost:8000

## API Documentation

Una vez iniciado el servidor, visita:
- http://localhost:8000/docs - Swagger UI
- http://localhost:8000/redoc - ReDoc
