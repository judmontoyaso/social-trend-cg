from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv
import logging

# Cargar variables de entorno
load_dotenv()

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Inicializar FastAPI
app = FastAPI(
    title="Social Trends AI API",
    description="API para generar contenido basado en tendencias",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:3001")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configurar Gemini AI con la nueva librería google.genai
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")  # Modelo con soporte de Google Search

client = None
if GEMINI_API_KEY:
    client = genai.Client(api_key=GEMINI_API_KEY)
    logger.info(f"Gemini AI Client configurado con modelo: {GEMINI_MODEL}")
else:
    logger.warning("GEMINI_API_KEY no configurada")


# Modelos Pydantic
class TrendRequest(BaseModel):
    category: str  # "pet-treats" o "personal-brand"
    keywords: Optional[List[str]] = []


class ContentRequest(BaseModel):
    trend: str
    content_type: str  # "reel", "carousel", "post", "article"
    category: str  # "pet-treats" o "personal-brand"
    additional_context: Optional[str] = ""


class TrendResponse(BaseModel):
    trends: List[dict]
    category: str


class ContentResponse(BaseModel):
    content: dict
    content_type: str


@app.get("/")
async def root():
    return {
        "message": "Social Trends AI API",
        "version": "1.0.0",
        "endpoints": {
            "/api/trends": "GET - Obtener tendencias",
            "/api/generate-content": "POST - Generar contenido"
        }
    }


@app.post("/api/trends", response_model=TrendResponse)
async def get_trends(request: TrendRequest):
    """
    Busca tendencias REALES usando Gemini AI con Google Search grounding.
    REQUIERE keywords para hacer la búsqueda.
    """
    try:
        # SIEMPRE requiere keywords para buscar
        if not request.keywords or len(request.keywords) == 0:
            raise HTTPException(
                status_code=400,
                detail="Debes proporcionar un tema de búsqueda (keywords)"
            )
        
        if not client:
            raise HTTPException(
                status_code=500,
                detail="Gemini API no configurada para búsqueda de tendencias"
            )
        
        # Combinar keywords en tema de búsqueda
        search_topic = " ".join(request.keywords)
        logger.info(f"Buscando tendencias REALES con Gemini + Google Search sobre: {search_topic} ({request.category})")
        
        from scraper.real_time_scraper import search_real_trends_with_ai
        
        trends = await search_real_trends_with_ai(
            client=client,
            model_name=GEMINI_MODEL,
            topic=search_topic,
            category=request.category
        )
        
        return TrendResponse(
            trends=trends,
            category=request.category
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error buscando tendencias: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/generate-content", response_model=ContentResponse)
async def generate_content(request: ContentRequest):
    """
    Genera contenido usando Gemini AI basado en una tendencia
    """
    try:
        if not client:
            raise HTTPException(
                status_code=500,
                detail="Gemini API no configurada"
            )
        
        logger.info(f"Generando contenido tipo: {request.content_type}")
        
        from generator.content_generator import generate_content_with_ai
        
        content = await generate_content_with_ai(
            client=client,
            model_name=GEMINI_MODEL,
            trend=request.trend,
            content_type=request.content_type,
            category=request.category,
            additional_context=request.additional_context
        )
        
        return ContentResponse(
            content=content,
            content_type=request.content_type
        )
    except Exception as e:
        logger.error(f"Error generando contenido: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
async def health_check():
    """
    Health check endpoint
    """
    gemini_status = "configured" if client else "not_configured"
    
    return {
        "status": "healthy",
        "gemini_ai": gemini_status
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
