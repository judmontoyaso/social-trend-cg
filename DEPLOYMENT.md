# 🚀 Guía de Despliegue

Esta guía te ayudará a desplegar la aplicación en producción de manera separada: Frontend en Vercel y Backend en Railway/Render.

## 📋 Preparación

Antes de comenzar, asegúrate de tener:
- [ ] Cuenta en GitHub
- [ ] Cuenta en Vercel (para frontend)
- [ ] Cuenta en Railway o Render (para backend)
- [ ] API Key de Google Gemini

## 🎨 Desplegar Frontend (Vercel)

### 1. Preparar el Proyecto

Asegúrate de que tu `next.config.js` esté configurado:

```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  env: {
    NEXT_PUBLIC_BACKEND_URL: process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000',
  },
}

module.exports = nextConfig
```

### 2. Push a GitHub

```bash
git add .
git commit -m "Ready for deployment"
git push origin main
```

### 3. Desplegar en Vercel

1. Ve a [vercel.com](https://vercel.com)
2. Click en "New Project"
3. Importa tu repositorio desde GitHub
4. Configura las variables de entorno:
   - `NEXT_PUBLIC_BACKEND_URL`: URL de tu backend en producción
   - `GEMINI_API_KEY`: Tu API key de Gemini

5. Click en "Deploy"

### 4. Configuración Post-Deploy

Una vez desplegado, copia tu URL de Vercel (ej: `https://tu-app.vercel.app`)

## 🐍 Desplegar Backend (Railway)

### 1. Preparar el Backend

Crea un archivo `Procfile` en la raíz del proyecto:

```
web: cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT
```

O crea `railway.json` en la carpeta backend:

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uvicorn main:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

### 2. Desplegar en Railway

1. Ve a [railway.app](https://railway.app)
2. Click en "New Project"
3. Selecciona "Deploy from GitHub repo"
4. Selecciona tu repositorio
5. Configura las variables de entorno:
   - `GEMINI_API_KEY`: Tu API key
   - `FRONTEND_URL`: Tu URL de Vercel
6. En Settings → Root Directory, establece: `backend`
7. Deploy

### 3. Obtener la URL del Backend

Copia la URL que Railway te proporciona (ej: `https://tu-backend.railway.app`)

## 🔄 Conectar Frontend y Backend

### 1. Actualizar Variables de Entorno en Vercel

Ve a tu proyecto en Vercel:
1. Settings → Environment Variables
2. Edita `NEXT_PUBLIC_BACKEND_URL` con la URL de Railway
3. Redeploy el proyecto

### 2. Actualizar CORS en el Backend

Asegúrate de que en `backend/main.py` esté configurado:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        os.getenv("FRONTEND_URL", "http://localhost:3000"),
        "https://tu-app.vercel.app"  # Añade tu URL de Vercel
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 🔍 Alternativa: Render para Backend

### 1. Crear `render.yaml` en la raíz

```yaml
services:
  - type: web
    name: social-trends-backend
    env: python
    region: oregon
    buildCommand: cd backend && pip install -r requirements.txt
    startCommand: cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: GEMINI_API_KEY
        sync: false
      - key: FRONTEND_URL
        sync: false
      - key: PYTHON_VERSION
        value: 3.11.0
```

### 2. Desplegar en Render

1. Ve a [render.com](https://render.com)
2. Click en "New +"
3. Selecciona "Web Service"
4. Conecta tu repositorio de GitHub
5. Configura:
   - Name: social-trends-backend
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. Añade variables de entorno
7. Deploy

## 🧪 Verificar el Despliegue

### Backend
```bash
curl https://tu-backend.railway.app/api/health
```

Deberías recibir:
```json
{
  "status": "healthy",
  "gemini_ai": "configured"
}
```

### Frontend
1. Visita tu URL de Vercel
2. Ve a Pet Treats o Personal Brand
3. Haz clic en "Buscar Tendencias"
4. Verifica que se conecte correctamente

## 🐛 Troubleshooting

### Error de CORS
- Verifica que `FRONTEND_URL` en el backend incluya tu URL de Vercel
- Asegúrate de que no haya trailing slash en las URLs

### Backend no responde
- Revisa los logs en Railway/Render
- Verifica que todas las dependencias estén instaladas
- Confirma que la API key de Gemini sea válida

### Frontend no se conecta
- Verifica `NEXT_PUBLIC_BACKEND_URL` en Vercel
- Asegúrate de que la URL del backend sea correcta
- Redeploy después de cambiar variables de entorno

## 📊 Monitoreo

### Railway
- Ve a tu proyecto → Deployments
- Revisa los logs en tiempo real
- Configura alertas de uptime

### Vercel
- Ve a tu proyecto → Analytics
- Revisa el performance
- Configura integraciones con Sentry

## 💰 Costos Estimados

### Tier Gratuito
- **Vercel**: Hobby tier (gratis)
  - 100 GB bandwidth/mes
  - Builds ilimitados
  
- **Railway**: $5 crédito gratis/mes
  - ~500 horas de uptime
  - Después: ~$5-10/mes

- **Render**: Free tier
  - Spins down después de inactividad
  - 750 horas/mes gratis

### Producción Recomendada
- **Vercel Pro**: $20/mes
- **Railway**: ~$10-20/mes
- **Render**: $7/mes por servicio

## 🔐 Seguridad

1. **Nunca** commits tu `.env` con API keys
2. Usa variables de entorno en las plataformas
3. Configura rate limiting en el backend
4. Implementa autenticación si es necesario

## 📝 Checklist de Despliegue

- [ ] Backend desplegado y funcionando
- [ ] Frontend desplegado en Vercel
- [ ] Variables de entorno configuradas
- [ ] CORS configurado correctamente
- [ ] URLs actualizadas en ambos servicios
- [ ] Health check funcionando
- [ ] Prueba de extremo a extremo completada
- [ ] Monitoreo configurado
- [ ] Documentación actualizada

## 🎉 ¡Listo!

Tu aplicación ahora está en producción y lista para generar contenido con IA.

**URLs importantes:**
- Frontend: `https://tu-app.vercel.app`
- Backend: `https://tu-backend.railway.app`
- API Docs: `https://tu-backend.railway.app/docs`
