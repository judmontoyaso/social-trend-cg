# 📁 Estructura del Proyecto

```
social-trend-cg/
│
├── 📱 FRONTEND (Next.js 14)
│   ├── app/
│   │   ├── layout.tsx              # Layout principal
│   │   ├── page.tsx                # Página de inicio
│   │   ├── globals.css             # Estilos globales
│   │   │
│   │   ├── pet-treats/             # 🐾 Módulo Pet Treats
│   │   │   └── page.tsx            # UI para galletas de perros
│   │   │
│   │   └── personal-brand/         # 👨‍💻 Módulo Personal Brand
│   │       └── page.tsx            # UI para artículos técnicos
│   │
│   ├── package.json                # Dependencias Node.js
│   ├── tsconfig.json              # Configuración TypeScript
│   ├── tailwind.config.ts         # Configuración Tailwind
│   ├── next.config.js             # Configuración Next.js
│   ├── .env.local                 # Variables de entorno (local)
│   └── .env.example               # Template de variables
│
├── 🐍 BACKEND (Python FastAPI)
│   ├── backend/
│   │   ├── scraper/               # 🔍 Web Scraping
│   │   │   ├── __init__.py
│   │   │   └── trend_scraper.py   # Detección de tendencias
│   │   │
│   │   ├── generator/             # ✨ Generación IA
│   │   │   ├── __init__.py
│   │   │   └── content_generator.py # Gemini AI integration
│   │   │
│   │   ├── main.py                # API FastAPI principal
│   │   ├── requirements.txt       # Dependencias Python
│   │   ├── .env                   # Variables de entorno
│   │   ├── .env.example           # Template
│   │   └── README.md              # Docs del backend
│   │
├── 📚 DOCUMENTACIÓN
│   ├── README.md                  # Documentación principal
│   ├── QUICKSTART.md              # Guía de inicio rápido
│   ├── EXAMPLES.md                # Ejemplos de uso
│   ├── DEPLOYMENT.md              # Guía de despliegue
│   └── PROJECT_STRUCTURE.md       # Este archivo
│
├── 🛠️ SCRIPTS
│   ├── start-backend.ps1          # Iniciar backend (Windows)
│   └── start-backend.sh           # Iniciar backend (Linux/Mac)
│
├── ⚙️ CONFIGURACIÓN
│   ├── .gitignore                 # Archivos ignorados por Git
│   ├── .github/
│   │   └── copilot-instructions.md
│   └── postcss.config.mjs         # PostCSS config
│
└── 📦 node_modules/               # Dependencias instaladas (no commitear)
```

## 🔄 Flujo de Datos

```
┌─────────────────────────────────────────────────────────────┐
│                         USUARIO                              │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│              FRONTEND (Next.js - Puerto 3000)                │
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Inicio     │  │ Pet Treats   │  │Personal Brand│      │
│  │   page.tsx   │  │  page.tsx    │  │  page.tsx    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└────────────────────────────┬────────────────────────────────┘
                             │ HTTP Requests
                             ▼
┌─────────────────────────────────────────────────────────────┐
│             BACKEND (FastAPI - Puerto 8000)                  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                   main.py (API)                       │   │
│  │  ┌─────────────────┐      ┌──────────────────────┐  │   │
│  │  │  /api/trends    │      │ /api/generate-content│  │   │
│  │  └────────┬────────┘      └──────────┬───────────┘  │   │
│  └───────────┼─────────────────────────┼──────────────┘   │
│              │                           │                   │
│              ▼                           ▼                   │
│  ┌──────────────────────┐    ┌─────────────────────────┐   │
│  │   scraper/           │    │     generator/          │   │
│  │ trend_scraper.py     │    │ content_generator.py    │   │
│  │                      │    │                         │   │
│  │ • Detecta tendencias │    │ • Construye prompts     │   │
│  │ • Filtra por keywords│    │ • Llama a Gemini AI     │   │
│  │ • Retorna data       │    │ • Parsea respuestas     │   │
│  └──────────────────────┘    └───────────┬─────────────┘   │
└──────────────────────────────────────────┼─────────────────┘
                                            │
                                            ▼
                             ┌─────────────────────────┐
                             │     GEMINI AI API       │
                             │  (Google Cloud)         │
                             └─────────────────────────┘
```

## 🎯 Componentes Principales

### Frontend Components

#### 1. **Home Page** (`app/page.tsx`)
- Landing page con navegación a módulos
- Cards interactivos para Pet Treats y Personal Brand

#### 2. **Pet Treats Module** (`app/pet-treats/page.tsx`)
- Búsqueda de tendencias
- Selección de tendencias
- Generación de contenido (Reel, Carousel, Post)
- Visualización de contenido generado

#### 3. **Personal Brand Module** (`app/personal-brand/page.tsx`)
- Búsqueda de tendencias tech
- Input personalizado de temas
- Generación de artículos
- Visualización estructurada

### Backend Components

#### 1. **API Endpoints** (`backend/main.py`)
- `POST /api/trends` - Obtiene tendencias
- `POST /api/generate-content` - Genera contenido con IA
- `GET /api/health` - Health check

#### 2. **Trend Scraper** (`backend/scraper/trend_scraper.py`)
- `scrape_trends()` - Función principal
- `scrape_pet_treats_trends()` - Tendencias pet treats
- `scrape_tech_trends()` - Tendencias tech/data

#### 3. **Content Generator** (`backend/generator/content_generator.py`)
- `generate_content_with_ai()` - Función principal
- `build_prompt()` - Construcción de prompts
- `parse_ai_response()` - Parseo de respuestas JSON

## 🔐 Variables de Entorno

### Frontend (`.env.local`)
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

### Backend (`.env`)
```env
GEMINI_API_KEY=AIzaSyCsyeSdM98vUMRO2PPvLU3KMjr_aDclQlA
FRONTEND_URL=http://localhost:3000
```

## 📦 Dependencias

### Frontend
- **next** (14.2.16) - Framework React
- **react** (18.3.1) - Biblioteca UI
- **typescript** (5.x) - Tipado estático
- **tailwindcss** (3.4.1) - Estilos
- **lucide-react** (0.454.0) - Iconos
- **axios** (1.7.7) - HTTP client

### Backend
- **fastapi** (0.115.4) - Framework web
- **uvicorn** (0.32.0) - Servidor ASGI
- **google-generativeai** (0.8.3) - Gemini AI
- **beautifulsoup4** (4.12.3) - Web scraping
- **python-dotenv** (1.0.1) - Variables de entorno
- **pydantic** (2.9.2) - Validación de datos

## 🚀 Puertos

- **Frontend**: `3000`
- **Backend**: `8000`
- **Docs API**: `8000/docs`

## 📊 Tipos de Contenido Generado

### Pet Treats
1. **Reel** - Videos cortos para Instagram/TikTok
2. **Carousel** - Carruseles educativos multi-slide
3. **Post** - Posts simples con imagen

### Personal Brand
1. **Article** - Artículos técnicos estructurados
   - Título y subtítulo
   - Secciones con contenido
   - Ejemplos de código
   - Conclusión
   - Tags

## 🔄 Próximas Mejoras

- [ ] Implementar scraping real de APIs sociales
- [ ] Añadir autenticación de usuarios
- [ ] Guardar contenido generado en base de datos
- [ ] Sistema de plantillas personalizables
- [ ] Integración con plataformas de publicación
- [ ] Analytics y métricas de contenido
- [ ] Soporte multi-idioma
- [ ] Sistema de feedback sobre contenido generado
