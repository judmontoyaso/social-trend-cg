# 📱 Ejemplos de Uso

## Módulo Pet Treats 🐾

### Tipos de Contenido Generado

#### 1. Reel de Instagram
```json
{
  "hook": "¿Tu perro merece lo mejor? 🐕",
  "concept": "Reel mostrando el proceso de hacer galletas saludables caseras",
  "script": [
    "Hook: ¿Tu perro merece lo mejor?",
    "Ingredientes 100% naturales",
    "Sin conservantes ni aditivos",
    "Tu perro te lo agradecerá"
  ],
  "visual_suggestions": [
    "Primer plano de perro feliz",
    "Ingredientes naturales en mesa",
    "Proceso de preparación",
    "Perro comiendo galleta"
  ],
  "music_style": "Upbeat, alegre, familiar",
  "duration": "15-30 segundos",
  "cta": "¡Síguenos para más recetas saludables! 🐾",
  "hashtags": [
    "#PerrosSaludables",
    "#GalletasParaPerros",
    "#SnacksNaturales",
    "#AmorCanino"
  ]
}
```

#### 2. Carrusel Educativo
```json
{
  "title": "5 Ingredientes que NUNCA debes dar a tu perro",
  "slides": [
    {
      "slide_number": 1,
      "title": "¡Atención! ⚠️",
      "content": "Estos ingredientes son tóxicos",
      "design_notes": "Fondo rojo, texto grande"
    },
    {
      "slide_number": 2,
      "title": "1. Chocolate 🍫",
      "content": "Contiene teobromina, tóxica para perros",
      "design_notes": "Ícono de chocolate tachado"
    }
  ],
  "caption": "La salud de tu mascota es lo primero...",
  "hashtags": ["#SaludCanina", "#TipsPerros"]
}
```

#### 3. Post Simple
```json
{
  "image_concept": "Perro feliz con galleta natural",
  "caption": "💚 Nuestras galletas están hechas con amor...",
  "hook": "¿Qué le das de snack a tu perro?",
  "body": "Los ingredientes naturales marcan la diferencia...",
  "cta": "¡Descubre nuestra línea de productos!",
  "hashtags": ["#SnacksNaturales", "#PerrosFelices"]
}
```

## Módulo Personal Brand 👨‍💻

### Ejemplo de Artículo Técnico

```markdown
# LLMs y RAG: Implementación práctica en producción

## Introducción
En este artículo exploraremos cómo implementar un sistema de Retrieval-Augmented Generation (RAG) en producción...

## Arquitectura
- Vector Database (Pinecone/Weaviate)
- LLM (GPT-4/Claude)
- Embedding Model
- API Backend

## Código de Ejemplo
```python
from langchain import VectorDB
from openai import OpenAI

class RAGSystem:
    def __init__(self):
        self.vectordb = VectorDB()
        self.llm = OpenAI()
    
    def query(self, question):
        # Retrieve relevant documents
        docs = self.vectordb.search(question)
        # Generate response
        return self.llm.generate(docs, question)
```

## Mejores Prácticas
- Chunking estratégico de documentos
- Selección del embedding model adecuado
- Optimización de prompts
- Manejo de contexto largo

## Conclusión
RAG permite combinar el conocimiento de LLMs con datos específicos...

#AI #MachineLearning #RAG #LLM #Python
```

## Tendencias Detectadas

### Pet Treats
1. Recetas caseras saludables (15.4K engagement)
2. Snacks sin gluten (12.3K engagement)
3. DIY galletas naturales (18.9K engagement)
4. Ingredientes vs procesados (9.8K engagement)
5. Premios para entrenamiento (14.2K engagement)

### Tech/Data
1. LLMs y RAG (8.4K engagement)
2. Data Engineering con dbt (6.7K engagement)
3. Arquitectura microservicios AWS (11.2K engagement)
4. ML en bioinformática (5.8K engagement)
5. MLOps producción (9.4K engagement)
6. Prompt Engineering (12.3K engagement)
7. Data Lakehouse (7.2K engagement)

## Flujo de Trabajo Recomendado

### Para Pet Treats:
1. **Buscar Tendencias** → Ver qué contenido está funcionando
2. **Seleccionar Tendencia** → Elegir la más relevante para tu marca
3. **Elegir Formato** → Reel, Carrusel o Post
4. **Generar Contenido** → Usar IA para crear el contenido
5. **Personalizar** → Ajustar a tu voz de marca
6. **Programar Publicación** → Usar Later, Buffer, etc.

### Para Personal Brand:
1. **Identificar Tema** → Tendencia o tema específico
2. **Generar Artículo** → Crear estructura completa
3. **Agregar Experiencia Personal** → Casos de uso reales
4. **Añadir Código/Ejemplos** → Demostraciones prácticas
5. **Optimizar SEO** → Tags y título
6. **Publicar** → LinkedIn, Medium, Dev.to

## Tips de Personalización

### Ajustar el Tono
Edita `backend/generator/content_generator.py`:
- Modifica `brand_context` para cada categoría
- Ajusta instrucciones en los prompts
- Añade restricciones específicas

### Añadir Más Fuentes de Tendencias
Edita `backend/scraper/trend_scraper.py`:
- Implementa scraping real de Twitter API
- Añade Instagram Graph API
- Integra Google Trends API

### Mejorar Generación de Contenido
- Usa modelos más avanzados (Gemini Pro 1.5)
- Implementa chain-of-thought prompting
- Añade ejemplos few-shot en los prompts
