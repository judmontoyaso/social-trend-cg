"""
Generador de contenido usando Gemini AI
"""
import logging
from typing import Dict
import json
from google.genai import types

logger = logging.getLogger(__name__)


async def generate_content_with_ai(
    client,
    model_name: str,
    trend: str,
    content_type: str,
    category: str,
    additional_context: str = ""
) -> Dict:
    """
    Genera contenido usando Gemini AI
    """
    
    prompt = build_prompt(trend, content_type, category, additional_context)
    
    try:
        config = types.GenerateContentConfig(
            temperature=0.8,
            top_p=0.95,
            max_output_tokens=8192
        )
        
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=config
        )
        content = parse_ai_response(response.text, content_type)
        return content
    except Exception as e:
        logger.error(f"Error generando contenido con AI: {str(e)}")
        raise


def build_prompt(trend: str, content_type: str, category: str, additional_context: str) -> str:
    """
    Construye el prompt para Gemini AI según el tipo de contenido
    """
    
    if category == "pet-treats":
        brand_context = """
        Contexto de marca: Somos una marca de galletas saludables para perros.
        Nuestros valores: Salud, calidad, amor por las mascotas, ingredientes naturales.
        Tono: Amigable, cercano, educativo, pero profesional.
        """
    else:  # personal-brand
        brand_context = """
        Contexto profesional: Ingeniero y analista de datos especializado en:
        - Ingeniería biológica
        - Ingeniería y análisis de datos
        - Cloud infrastructure (AWS, Azure, GCP)
        - Machine Learning e IA
        - LLMs e IA generativa
        Tono: Profesional, técnico pero accesible, educativo, basado en experiencia.
        """
    
    if content_type == "reel":
        return f"""
        {brand_context}
        
        Tendencia actual: {trend}
        {additional_context}
        
        Crea una idea completa para un REEL de Instagram con la siguiente estructura en JSON:
        {{
            "hook": "Primer 3 segundos para captar atención",
            "concept": "Concepto general del reel",
            "script": ["Línea 1", "Línea 2", "Línea 3", ...],
            "visual_suggestions": ["Sugerencia visual 1", "Sugerencia visual 2", ...],
            "music_style": "Estilo de música sugerido",
            "duration": "Duración estimada en segundos",
            "cta": "Call to action final",
            "hashtags": ["#hashtag1", "#hashtag2", ...]
        }}
        
        Responde SOLO con el JSON, sin texto adicional.
        """
    
    elif content_type == "carousel":
        return f"""
        {brand_context}
        
        Tendencia actual: {trend}
        {additional_context}
        
        Crea un carrusel educativo de Instagram (5-10 slides) en formato JSON:
        {{
            "title": "Título del carrusel",
            "slides": [
                {{
                    "slide_number": 1,
                    "title": "Título del slide",
                    "content": "Contenido principal",
                    "design_notes": "Sugerencias de diseño"
                }},
                ...
            ],
            "caption": "Caption completo para el post",
            "hashtags": ["#hashtag1", "#hashtag2", ...]
        }}
        
        Responde SOLO con el JSON, sin texto adicional.
        """
    
    elif content_type == "post":
        return f"""
        {brand_context}
        
        Tendencia actual: {trend}
        {additional_context}
        
        Crea un post para Instagram/Facebook en formato JSON:
        {{
            "image_concept": "Descripción de la imagen o gráfico sugerido",
            "caption": "Caption completo del post",
            "hook": "Primera línea para captar atención",
            "body": "Cuerpo del mensaje",
            "cta": "Call to action",
            "hashtags": ["#hashtag1", "#hashtag2", ...]
        }}
        
        Responde SOLO con el JSON, sin texto adicional.
        """
    
    elif content_type == "article":
        return f"""
        {brand_context}
        
        Tendencia/tema actual: {trend}
        {additional_context}
        
        Crea un artículo técnico para LinkedIn, Medium o Dev.to en formato JSON:
        {{
            "title": "Título del artículo",
            "subtitle": "Subtítulo o descripción corta",
            "sections": [
                {{
                    "heading": "Título de sección",
                    "content": "Contenido de la sección (puede incluir bullet points como \\n- Item 1\\n- Item 2)",
                    "code_example": "Ejemplo de código si aplica (opcional)"
                }},
                ...
            ],
            "conclusion": "Conclusión del artículo",
            "tags": ["tag1", "tag2", ...],
            "estimated_reading_time": "X minutos"
        }}
        
        Responde SOLO con el JSON, sin texto adicional.
        """
    
    else:
        # Default fallback
        return f"""
        {brand_context}
        
        Tema: {trend}
        {additional_context}
        
        Genera contenido relevante basado en este tema.
        """


def parse_ai_response(response_text: str, content_type: str) -> Dict:
    """
    Parsea la respuesta de Gemini AI
    """
    try:
        # Limpiar la respuesta
        cleaned = response_text.strip()
        
        # Remover markdown code blocks si existen
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        elif cleaned.startswith("```"):
            cleaned = cleaned[3:]
        
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        
        cleaned = cleaned.strip()
        
        # Parsear JSON
        content = json.loads(cleaned)
        
        return content
    except json.JSONDecodeError as e:
        logger.error(f"Error parseando JSON: {str(e)}")
        logger.error(f"Respuesta recibida: {response_text}")
        
        # Fallback: retornar estructura básica con el texto
        return {
            "content_type": content_type,
            "raw_response": response_text,
            "error": "Could not parse JSON response"
        }
