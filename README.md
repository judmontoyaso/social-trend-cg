# 🚀 Social Trends AI Content Generator

Aplicación completa para generar contenido estratégico basado en tendencias de redes sociales usando IA generativa.

## 📋 Descripción

Esta aplicación consta de dos módulos principales:

### 🐾 Módulo 1: Pet Treats
Genera contenido para tu marca de galletas para perros basado en tendencias de redes sociales:
- 📱 Ideas para Reels de Instagram
- 📊 Carruseles educativos
- 📝 Posts con copywriting optimizado
- 🔍 Análisis de tendencias en tiempo real

### 👨‍💻 Módulo 2: Personal Brand
Crea artículos técnicos para LinkedIn, Medium y Dev.to para posicionar tu marca personal en:
- 📊 Ingeniería y análisis de datos
- 🤖 Machine Learning e IA
- ☁️ Cloud infrastructure
- 🧬 Ingeniería biológica
- 🔮 LLMs e IA generativa

## 🏗️ Arquitectura

```
social-trend-cg/
├── app/                      # Frontend Next.js 14
│   ├── pet-treats/          # Módulo Pet Treats
│   ├── personal-brand/      # Módulo Personal Brand
│   └── globals.css
├── backend/                  # Backend Python FastAPI
│   ├── scraper/             # Web scraping de tendencias
│   ├── generator/           # Generación de contenido con Gemini AI
│   └── main.py              # API principal
└── ...
```

## 🛠️ Tecnologías

### Frontend
- **Next.js 14** - Framework React con App Router
- **TypeScript** - Tipado estático
- **Tailwind CSS** - Estilos utility-first
- **Lucide React** - Iconos

### Backend
- **FastAPI** - Framework web Python
- **Google Gemini AI** - Generación de contenido (gemini-2.5-flash)
- **BeautifulSoup4** - Web scraping
- **Uvicorn** - Servidor ASGI

## 🚀 Instalación y Configuración

### Requisitos Previos
- Node.js 18+ y npm
- Python 3.8+
- API Key de Google Gemini

### 1️⃣ Configurar Frontend (Next.js)

```bash
# Instalar dependencias
npm install

# Configurar variables de entorno
cp .env.example .env.local

# Editar .env.local y añadir:
# NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
# GEMINI_API_KEY=tu_api_key_aqui
```

### 2️⃣ Configurar Backend (Python)

```bash
# Navegar al directorio backend
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env

# Editar .env y añadir tu API key:
# GEMINI_API_KEY=AIzaSyCsyeSdM98vUMRO2PPvLU3KMjr_aDclQlA
# FRONTEND_URL=http://localhost:3000
```

## ▶️ Ejecución

### Opción 1: Ejecutar Manualmente

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
# Backend corriendo en http://localhost:8000
```

**Terminal 2 - Frontend:**
```bash
npm run dev
# Frontend corriendo en http://localhost:3000
```

### Opción 2: Scripts de Inicio (Windows)

**Backend:**
```powershell
.\start-backend.ps1
```

**Frontend:**
```bash
npm run dev
```

## 🎯 Uso

### Módulo Pet Treats
1. Accede a http://localhost:3000/pet-treats
2. Haz clic en "Buscar Tendencias"
3. Selecciona una tendencia de la lista
4. Elige el tipo de contenido (Reel, Carousel o Post)
5. Haz clic en "Generar Contenido con IA"
6. Revisa y edita el contenido generado

### Módulo Personal Brand
1. Accede a http://localhost:3000/personal-brand
2. Busca tendencias o escribe un tema personalizado
3. Haz clic en "Generar Artículo con IA"
4. Revisa el artículo completo con secciones estructuradas
5. Copia el contenido para publicar en LinkedIn, Medium o Dev.to

## 🔌 API Endpoints

### `POST /api/trends`
Obtiene tendencias basadas en categoría.

**Request:**
```json
{
  "category": "pet-treats",
  "keywords": ["saludable", "natural"]
}
```

**Response:**
```json
{
  "trends": [
    {
      "id": 1,
      "title": "Recetas caseras de galletas saludables para perros",
      "engagement": 15420,
      "platform": "Instagram",
      "keywords": ["recetas", "saludable"],
      "sentiment": "positive"
    }
  ],
  "category": "pet-treats"
}
```

### `POST /api/generate-content`
Genera contenido usando Gemini AI.

**Request:**
```json
{
  "trend": "Recetas caseras de galletas saludables",
  "content_type": "reel",
  "category": "pet-treats",
  "additional_context": "Engagement alto"
}
```

**Response:**
```json
{
  "content": {
    "hook": "¿Tu perro merece lo mejor?",
    "concept": "Reel mostrando receta fácil",
    "script": ["Línea 1", "Línea 2"],
    "hashtags": ["#PerrosSaludables", "#GalletasCaseras"]
  },
  "content_type": "reel"
}
```

## 🔐 Variables de Entorno

### Frontend (.env.local)
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
GEMINI_API_KEY=tu_api_key_aqui
```

### Backend (.env)
```env
GEMINI_API_KEY=tu_api_key_aqui
FRONTEND_URL=http://localhost:3000
```

## 📦 Despliegue

### Frontend (Vercel)
1. Push tu código a GitHub
2. Conecta tu repositorio en Vercel
3. Configura las variables de entorno
4. Deploy automático

### Backend (Railway/Render)
1. Push la carpeta backend a un repositorio
2. Conecta en Railway o Render
3. Configura las variables de entorno
4. Deploy automático

**Nota:** Asegúrate de actualizar `NEXT_PUBLIC_BACKEND_URL` con la URL de producción del backend.

## 🎨 Personalización

### Añadir Nuevas Tendencias
Edita `backend/scraper/trend_scraper.py` para añadir fuentes de tendencias reales o actualizar las simuladas.

### Modificar Prompts de IA
Edita `backend/generator/content_generator.py` para personalizar los prompts de Gemini AI según tus necesidades.

### Estilos y UI
Todos los estilos usan Tailwind CSS. Modifica las clases en los archivos `.tsx` para personalizar la apariencia.

## 🐛 Troubleshooting

### El backend no inicia
- Verifica que Python 3.8+ esté instalado
- Asegúrate de haber activado el entorno virtual
- Revisa que todas las dependencias estén instaladas

### Error de CORS
- Verifica que `FRONTEND_URL` en el backend coincida con la URL del frontend
- En desarrollo, debería ser `http://localhost:3000`

### Gemini API no responde
- Verifica que tu API key sea válida
- Revisa que tengas cuota disponible en tu cuenta de Google Cloud
- Consulta los logs del backend para más detalles

## 📝 Licencia

Este proyecto es de código abierto bajo la licencia MIT.

## 👨‍💻 Autor

Desarrollado con ❤️ para generar contenido estratégico con IA.

---

**¿Necesitas ayuda?** Revisa la documentación de [Next.js](https://nextjs.org/docs) y [FastAPI](https://fastapi.tiangolo.com/).
