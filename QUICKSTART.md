# 🚀 Quick Start Guide

## Inicio Rápido

### Paso 1: Instalar Dependencias del Frontend
```bash
npm install
```

### Paso 2: Configurar Variables de Entorno

**Frontend (.env.local):**
```bash
cp .env.example .env.local
```

Edita `.env.local`:
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

**Backend (backend/.env):**
```bash
cd backend
cp .env.example .env
```

Edita `backend/.env`:
```env
GEMINI_API_KEY=AIzaSyCsyeSdM98vUMRO2PPvLU3KMjr_aDclQlA
FRONTEND_URL=http://localhost:3000
```

### Paso 3: Instalar Dependencias del Backend

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows)
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 4: Iniciar la Aplicación

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
npm run dev
```

### Paso 5: Acceder a la Aplicación

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

## 🎯 Módulos Disponibles

### 🐾 Pet Treats
http://localhost:3000/pet-treats
- Genera contenido para tu marca de galletas para perros
- Reels, Carruseles y Posts para Instagram

### 👨‍💻 Personal Brand
http://localhost:3000/personal-brand
- Crea artículos técnicos para LinkedIn, Medium y Dev.to
- Temas: Data Engineering, ML, Cloud, IA, etc.

## 🔧 Troubleshooting

### Si el frontend no se conecta al backend:
1. Verifica que el backend esté corriendo en http://localhost:8000
2. Revisa las variables de entorno en `.env.local`
3. Verifica la configuración de CORS en `backend/main.py`

### Si Gemini AI no responde:
1. Verifica tu API key en `backend/.env`
2. Asegúrate de tener cuota disponible
3. Revisa los logs del backend

## 📚 Más Información

Consulta el [README.md](README.md) principal para documentación completa.
