"""
Web scraper para obtener tendencias de redes sociales
"""
import asyncio
from typing import List, Dict
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


async def scrape_trends(category: str, keywords: List[str] = None) -> List[Dict]:
    """
    Simula el scraping de tendencias de redes sociales
    En producción, aquí implementarías scraping real de Twitter, Instagram, etc.
    """
    
    if category == "pet-treats":
        trends = await scrape_pet_treats_trends(keywords)
    elif category == "personal-brand":
        trends = await scrape_tech_trends(keywords)
    else:
        trends = []
    
    return trends


async def scrape_pet_treats_trends(keywords: List[str] = None) -> List[Dict]:
    """
    Obtiene tendencias relacionadas con galletas para perros, enfocadas en crecimiento de negocio
    y temas de alto interés para dueños de mascotas
    """
    # Tendencias actualizadas con referencias reales y enfoque en engagement
    base_trends = [
        {
            "id": 1,
            "title": "¿Tu perro tiene ansiedad? Ingredientes naturales que pueden ayudar",
            "engagement": 24580,
            "platform": "Instagram",
            "keywords": ["ansiedad", "calma", "CBD", "camomila", "bienestar"],
            "sentiment": "educational",
            "description": "Contenido sobre ingredientes calmantes naturales que ayudan con la ansiedad en perros",
            "reference": "Trending en #DogAnxiety con 2.3M posts",
            "business_angle": "Posiciona tus galletas como funcionales para el bienestar emocional",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 2,
            "title": "5 señales de que tu perro tiene alergia alimentaria",
            "engagement": 31200,
            "platform": "TikTok",
            "keywords": ["alergias", "sensibilidad", "sin gluten", "hipoalergénico", "salud"],
            "sentiment": "educational",
            "description": "Contenido viral sobre cómo identificar alergias alimentarias en perros",
            "reference": "Viral en TikTok con 15M views bajo #DogAllergies",
            "business_angle": "Destaca tus opciones sin alérgenos (sin trigo, sin lácteos, etc)",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 3,
            "title": "Receta de galletas con calabaza: beneficios digestivos",
            "engagement": 18900,
            "platform": "Instagram",
            "keywords": ["calabaza", "digestión", "fibra", "DIY", "receta"],
            "sentiment": "positive",
            "description": "Tutorial de receta casera que los dueños aman (y posiciona tu marca)",
            "reference": "Trending en #DogTreats con 1.8M posts",
            "business_angle": "Muestra tu proceso artesanal y luego ofrece tu producto listo",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 4,
            "title": "La verdad sobre el xilitol: peligro mortal para perros",
            "engagement": 42100,
            "platform": "Facebook",
            "keywords": ["xilitol", "tóxico", "seguridad", "ingredientes prohibidos", "alerta"],
            "sentiment": "educational",
            "description": "Contenido de alerta sobre ingredientes peligrosos (genera confianza)",
            "reference": "Compartido 45K veces en grupos de dueños de perros",
            "business_angle": "Posiciona tu marca como segura y transparente con ingredientes",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 5,
            "title": "Entrenamiento con refuerzo positivo: mejores premios",
            "engagement": 19600,
            "platform": "Instagram",
            "keywords": ["entrenamiento", "premios", "refuerzo positivo", "cachorros", "obediencia"],
            "sentiment": "educational",
            "description": "Qué tipo de premios usar para entrenar (alta intención de compra)",
            "reference": "Popular en #DogTraining 3.4M posts",
            "business_angle": "Posiciona tus galletas como el premio perfecto para entrenar",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 6,
            "title": "Perros senior: nutrición especial después de los 7 años",
            "engagement": 16200,
            "platform": "LinkedIn",
            "keywords": ["perros senior", "nutrición", "articulaciones", "glucosamina", "edad"],
            "sentiment": "educational",
            "description": "Necesidades nutricionales de perros mayores (nicho de mercado)",
            "reference": "Artículos con alto engagement en #PetHealth",
            "business_angle": "Crea línea de snacks para perros senior con ingredientes específicos",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 7,
            "title": "¿Los perros pueden comer mantequilla de maní? Guía completa",
            "engagement": 28700,
            "platform": "TikTok",
            "keywords": ["mantequilla de maní", "seguro", "ingredientes", "recetas", "tutorial"],
            "sentiment": "positive",
            "description": "Contenido sobre ingredientes populares y seguros para perros",
            "reference": "27M views en #DogSnacks",
            "business_angle": "Promociona tu línea con mantequilla de maní natural (sin xilitol)",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 8,
            "title": "Razas propensas a sobrepeso: snacks saludables",
            "engagement": 14800,
            "platform": "Instagram",
            "keywords": ["sobrepeso", "obesidad", "bajas calorías", "control de peso", "salud"],
            "sentiment": "educational",
            "description": "Contenido sobre control de peso en razas específicas",
            "reference": "Trending en #HealthyDog",
            "business_angle": "Destaca opciones bajas en calorías y porciones controladas",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 9,
            "title": "DIY vs Comprado: ¿Qué es mejor para tu perro?",
            "engagement": 21300,
            "platform": "YouTube",
            "keywords": ["DIY", "comparación", "calidad", "tiempo", "conveniencia"],
            "sentiment": "comparative",
            "description": "Comparativa honesta que muestra valor de productos premium",
            "reference": "Videos virales con 500K+ views",
            "business_angle": "Muestra tu proceso, calidad e higiene vs casero improvisado",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 10,
            "title": "Superfoods para perros: arándanos, espinaca y más",
            "engagement": 25400,
            "platform": "Instagram",
            "keywords": ["superfoods", "antioxidantes", "arándanos", "premium", "nutrición"],
            "sentiment": "positive",
            "description": "Tendencia de ingredientes premium y funcionales",
            "reference": "Trending en #DogSuperfood",
            "business_angle": "Crea línea premium con superfoods y posiciona precio más alto",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 11,
            "title": "Perros con estómago sensible: qué pueden comer",
            "engagement": 19100,
            "platform": "Facebook",
            "keywords": ["estómago sensible", "fácil digestión", "proteína única", "suave"],
            "sentiment": "educational",
            "description": "Problema común que buscan solucionar (alta intención de compra)",
            "reference": "40K shares en grupos de mascotas",
            "business_angle": "Línea de snacks para estómagos sensibles con pocos ingredientes",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 12,
            "title": "Calcio natural para perros: huesos vs alternativas seguras",
            "engagement": 17200,
            "platform": "TikTok",
            "keywords": ["calcio", "huesos", "salud dental", "masticables", "seguridad"],
            "sentiment": "educational",
            "description": "Contenido sobre salud dental y necesidades de calcio",
            "reference": "Trending en #DogDentalHealth",
            "business_angle": "Promociona galletas duras que ayudan a limpiar dientes",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 13,
            "title": "La importancia del Omega-3 en la dieta canina",
            "engagement": 13600,
            "platform": "LinkedIn",
            "keywords": ["omega-3", "pelo brillante", "piel sana", "aceite de salmón"],
            "sentiment": "educational",
            "description": "Contenido educativo sobre beneficios específicos",
            "reference": "Popular en #PetNutrition",
            "business_angle": "Ingredientes funcionales que justifican precio premium",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 14,
            "title": "Snacks de emergencia: qué llevar en tus salidas con tu perro",
            "engagement": 22800,
            "platform": "Instagram",
            "keywords": ["portátil", "viajes", "senderismo", "outdoor", "práctico"],
            "sentiment": "positive",
            "description": "Enfocado en conveniencia y estilo de vida activo",
            "reference": "Trending en #DogHiking 890K posts",
            "business_angle": "Empaque portátil y práctico para llevar a todas partes",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 15,
            "title": "¿Por qué mi perro rechaza sus premios? Soluciones",
            "engagement": 15900,
            "platform": "Facebook",
            "keywords": ["rechazo", "selectivo", "sabor", "textura", "preferencias"],
            "sentiment": "problem-solving",
            "description": "Aborda objeciones comunes de compra",
            "reference": "Engagement alto en grupos de consulta",
            "business_angle": "Ofrece variedad de sabores y garantía de satisfacción",
            "timestamp": datetime.now().isoformat()
        }
    ]
    
    # Filtrar por keywords si se proporcionan
    if keywords:
        filtered_trends = []
        for trend in base_trends:
            if any(kw.lower() in " ".join(trend["keywords"]).lower() for kw in keywords):
                filtered_trends.append(trend)
        return filtered_trends if filtered_trends else base_trends
    
    return base_trends


async def scrape_tech_trends(keywords: List[str] = None) -> List[Dict]:
    """
    Obtiene tendencias de tecnología, datos, IA, cloud basadas en temas reales
    """
    base_trends = [
        {
            "id": 1,
            "title": "LangChain + RAG: Construyendo sistemas de Q&A empresariales",
            "engagement": 15420,
            "platform": "LinkedIn",
            "keywords": ["LangChain", "RAG", "vectorDB", "embeddings", "producción"],
            "sentiment": "technical",
            "description": "Implementación práctica de sistemas RAG usando LangChain, Pinecone y OpenAI",
            "reference": "Trending en #DataScience #AI",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 2,
            "title": "dbt + Snowflake: Modern Data Stack en 2025",
            "engagement": 12850,
            "platform": "Medium",
            "keywords": ["dbt", "snowflake", "data engineering", "analytics engineering"],
            "sentiment": "educational",
            "description": "Transformación de datos con dbt, testing, documentación y CI/CD",
            "reference": "#DataEngineering trending topic",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 3,
            "title": "AWS Lambda + EventBridge: Arquitectura Event-Driven",
            "engagement": 10200,
            "platform": "Dev.to",
            "keywords": ["AWS", "serverless", "event-driven", "lambda", "arquitectura"],
            "sentiment": "technical",
            "description": "Diseño de arquitecturas escalables con servicios serverless de AWS",
            "reference": "Popular en r/aws",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 4,
            "title": "AlphaFold3 y ML en descubrimiento de fármacos",
            "engagement": 8790,
            "platform": "LinkedIn",
            "keywords": ["ML", "bioinformática", "drug discovery", "proteínas", "DeepMind"],
            "sentiment": "research",
            "description": "Aplicaciones de ML en biología computacional y medicina de precisión",
            "reference": "Trending en #Biotech #AIinHealthcare",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 5,
            "title": "MLOps con MLflow y Kubernetes: Pipeline completo",
            "engagement": 11450,
            "platform": "Medium",
            "keywords": ["MLOps", "MLflow", "Kubernetes", "CI/CD", "model serving"],
            "sentiment": "technical",
            "description": "De Jupyter notebooks a producción: tracking, versionado y despliegue",
            "reference": "Hot topic en #MLOps",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 6,
            "title": "Fine-tuning de LLMs: Llama 3.3 vs Mistral vs Gemma",
            "engagement": 18300,
            "platform": "LinkedIn",
            "keywords": ["LLM", "fine-tuning", "Llama", "open-source", "LoRA"],
            "sentiment": "comparative",
            "description": "Comparativa práctica de modelos open-source y técnicas de fine-tuning",
            "reference": "Viral en #ArtificialIntelligence",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 7,
            "title": "Apache Iceberg: El futuro de los Data Lakehouses",
            "engagement": 9200,
            "platform": "Dev.to",
            "keywords": ["iceberg", "data lakehouse", "databricks", "table format"],
            "sentiment": "technical",
            "description": "Por qué Iceberg está ganando terreno vs Delta Lake y Hudi",
            "reference": "Trending en Hacker News",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 8,
            "title": "Terraform + AWS: IaC para arquitecturas multi-cuenta",
            "engagement": 13100,
            "platform": "Medium",
            "keywords": ["terraform", "IaC", "AWS", "DevOps", "cloud"],
            "sentiment": "technical",
            "description": "Gestión de infraestructura como código en organizaciones enterprise",
            "reference": "Popular en #DevOps #CloudEngineering",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 9,
            "title": "Vector Databases: Pinecone vs Weaviate vs Qdrant",
            "engagement": 14560,
            "platform": "LinkedIn",
            "keywords": ["vector database", "embeddings", "similarity search", "AI"],
            "sentiment": "comparative",
            "description": "Comparativa de rendimiento y casos de uso de VectorDBs",
            "reference": "Hot en #MachineLearning",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 10,
            "title": "CRISPR y análisis de datos genómicos con Python",
            "engagement": 7890,
            "platform": "Medium",
            "keywords": ["CRISPR", "genómica", "biopython", "análisis de datos"],
            "sentiment": "research",
            "description": "Análisis computacional de secuencias genéticas y edición genética",
            "reference": "Trending en #Bioinformatics",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 11,
            "title": "Azure OpenAI + Power BI: BI potenciado con IA",
            "engagement": 10900,
            "platform": "LinkedIn",
            "keywords": ["Azure", "OpenAI", "Power BI", "analytics", "LLM"],
            "sentiment": "technical",
            "description": "Integración de LLMs en dashboards para análisis conversacional",
            "reference": "Popular en #DataAnalytics",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 12,
            "title": "Apache Airflow: Orquestación de pipelines de datos complejos",
            "engagement": 9650,
            "platform": "Dev.to",
            "keywords": ["airflow", "data pipelines", "orchestration", "ETL"],
            "sentiment": "educational",
            "description": "Mejores prácticas para diseñar DAGs escalables y mantenibles",
            "reference": "Trending en #DataEngineering",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 13,
            "title": "GraphQL vs REST: Cuándo usar cada uno en 2025",
            "engagement": 11200,
            "platform": "Medium",
            "keywords": ["GraphQL", "REST", "API design", "backend"],
            "sentiment": "comparative",
            "description": "Análisis práctico con ejemplos reales de arquitecturas híbridas",
            "reference": "Debate activo en dev.to",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 14,
            "title": "Observabilidad: OpenTelemetry en arquitecturas distribuidas",
            "engagement": 8340,
            "platform": "LinkedIn",
            "keywords": ["observability", "OpenTelemetry", "monitoring", "microservices"],
            "sentiment": "technical",
            "description": "Implementación de traces, metrics y logs en sistemas complejos",
            "reference": "Hot topic en #SRE",
            "timestamp": datetime.now().isoformat()
        },
        {
            "id": 15,
            "title": "AI Agents con LangGraph: Multi-agent workflows",
            "engagement": 16890,
            "platform": "LinkedIn",
            "keywords": ["AI agents", "LangGraph", "autonomous agents", "workflows"],
            "sentiment": "technical",
            "description": "Construcción de sistemas multi-agente con memoria y herramientas",
            "reference": "Viral en #GenerativeAI",
            "timestamp": datetime.now().isoformat()
        }
    ]
    
    if keywords:
        filtered_trends = []
        for trend in base_trends:
            # Buscar en keywords, título y descripción
            trend_text = " ".join(trend["keywords"]).lower() + " " + trend["title"].lower()
            if trend.get("description"):
                trend_text += " " + trend["description"].lower()
            
            # Si alguna keyword coincide, incluir la tendencia
            if any(kw.lower() in trend_text for kw in keywords):
                filtered_trends.append(trend)
        
        return filtered_trends if filtered_trends else base_trends
    
    return base_trends
