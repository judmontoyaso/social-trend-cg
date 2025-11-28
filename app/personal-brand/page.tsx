'use client';

import { useState } from 'react';
import Link from 'next/link';
import { ArrowLeft, User, Search, Sparkles, TrendingUp, BookOpen } from 'lucide-react';

interface Trend {
  id: number;
  title: string;
  engagement: number;
  platform: string;
  keywords: string[];
  sentiment: string;
  description?: string;
  reference?: string;
  author?: string;
  date?: string;
  url?: string;
}

interface GeneratedContent {
  title?: string;
  subtitle?: string;
  sections?: Array<{
    heading: string;
    content: string;
    code_example?: string;
  }>;
  conclusion?: string;
  tags?: string[];
  estimated_reading_time?: string;
  raw_response?: string;
}

export default function PersonalBrand() {
  const [trends, setTrends] = useState<Trend[]>([]);
  const [loading, setLoading] = useState(false);
  const [selectedTrend, setSelectedTrend] = useState<Trend | null>(null);
  const [generatedContent, setGeneratedContent] = useState<GeneratedContent | null>(null);
  const [generating, setGenerating] = useState(false);
  const [customTopic, setCustomTopic] = useState('');

  const fetchTrends = async () => {
    // REQUERIR tema para buscar
    if (!customTopic || customTopic.trim() === '') {
      alert('Por favor escribe un tema para buscar tendencias (ej: Bioinformática, LangChain, Rust)');
      return;
    }

    setLoading(true);
    try {
      const searchKeywords = customTopic.trim().split(' ');
      
      const response = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'}/api/trends`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          category: 'personal-brand',
          keywords: searchKeywords,
        }),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Error al buscar tendencias');
      }

      const data = await response.json();
      setTrends(data.trends);
    } catch (error) {
      console.error('Error fetching trends:', error);
      alert(`Error: ${error instanceof Error ? error.message : 'No se pudo conectar con el backend'}`);
    } finally {
      setLoading(false);
    }
  };

  const generateArticle = async () => {
    const topicToUse = customTopic || selectedTrend?.title;
    if (!topicToUse) return;

    setGenerating(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'}/api/generate-content`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          trend: topicToUse,
          content_type: 'article',
          category: 'personal-brand',
          additional_context: selectedTrend 
            ? `Engagement: ${selectedTrend.engagement}, Plataforma: ${selectedTrend.platform}`
            : 'Tema personalizado',
        }),
      });

      const data = await response.json();
      setGeneratedContent(data.content);
    } catch (error) {
      console.error('Error generating content:', error);
      alert('Error al generar contenido. Verifica tu API key de Gemini.');
    } finally {
      setGenerating(false);
    }
  };

  const topics = [
    'LangChain + RAG',
    'MLOps & Model Serving',
    'AWS Serverless',
    'Data Lakehouses (Iceberg/Delta)',
    'Vector Databases',
    'Fine-tuning LLMs',
    'dbt + Modern Data Stack',
    'Terraform & IaC',
    'Bioinformática & ML',
    'AI Agents & Workflows',
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <Link href="/" className="inline-flex items-center text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white mb-4">
            <ArrowLeft className="w-5 h-5 mr-2" />
            Volver al inicio
          </Link>
          <div className="flex items-center">
            <User className="w-12 h-12 text-blue-500 mr-4" />
            <div>
              <h1 className="text-4xl font-bold text-gray-800 dark:text-white">
                Personal Brand Content Generator
              </h1>
              <p className="text-gray-600 dark:text-gray-300 mt-2">
                Crea artículos técnicos para LinkedIn, Medium y Dev.to
              </p>
            </div>
          </div>
        </div>

        {/* Quick Topics */}
        <div className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-6 mb-8">
          <h2 className="text-xl font-bold text-gray-800 dark:text-white mb-4">
            Áreas de Especialización
          </h2>
          <div className="flex flex-wrap gap-3">
            {topics.map((topic) => (
              <button
                key={topic}
                onClick={() => setCustomTopic(topic)}
                className={`px-4 py-2 rounded-full text-sm font-medium transition-all ${
                  customTopic === topic
                    ? 'bg-blue-500 text-white'
                    : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-200'
                }`}
              >
                {topic}
              </button>
            ))}
          </div>
        </div>

        <div className="grid lg:grid-cols-2 gap-8">
          {/* Panel de Tendencias */}
          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-6">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-2xl font-bold text-gray-800 dark:text-white flex items-center">
                <TrendingUp className="w-6 h-6 mr-2 text-blue-500" />
                Tendencias Tech
              </h2>
              <button
                onClick={fetchTrends}
                disabled={loading}
                className="bg-blue-500 text-white px-4 py-2 rounded-lg hover:bg-blue-600 disabled:opacity-50 flex items-center"
              >
                <Search className="w-4 h-4 mr-2" />
                {loading ? 'Buscando...' : customTopic ? 'Buscar Tema' : 'Ver Tendencias'}
              </button>
            </div>

            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Buscar tendencias sobre un tema específico:
              </label>
              <div className="flex gap-2">
                <input
                  type="text"
                  value={customTopic}
                  onChange={(e) => setCustomTopic(e.target.value)}
                  onKeyPress={(e) => {
                    if (e.key === 'Enter' && customTopic) {
                      fetchTrends();
                    }
                  }}
                  placeholder="Ej: Bioinformática, LangChain, Rust..."
                  className="flex-1 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-700 text-gray-800 dark:text-white"
                />
                {customTopic && (
                  <button
                    onClick={fetchTrends}
                    disabled={loading}
                    className="bg-blue-500 text-white px-4 py-2 rounded-lg hover:bg-blue-600 disabled:opacity-50 flex items-center gap-2"
                  >
                    <Search className="w-4 h-4" />
                    Buscar
                  </button>
                )}
              </div>
            </div>

            <div className="space-y-4 max-h-[500px] overflow-y-auto">
              {trends.length === 0 ? (
                <div className="text-center py-12 text-gray-500">
                  <TrendingUp className="w-16 h-16 mx-auto mb-4 opacity-50" />
                  <p className="font-medium mb-2">Escribe un tema para buscar tendencias reales</p>
                  <p className="text-sm">Ejemplos: Bioinformática, LangChain, Rust, Machine Learning</p>
                </div>
              ) : (
                trends.map((trend) => (
                  <div
                    key={trend.id}
                    onClick={() => {
                      setSelectedTrend(trend);
                      setCustomTopic('');
                    }}
                    className={`p-4 border-2 rounded-lg cursor-pointer transition-all hover:shadow-md ${
                      selectedTrend?.id === trend.id
                        ? 'border-blue-500 bg-blue-50 dark:bg-blue-900/20'
                        : 'border-gray-200 dark:border-gray-700 hover:border-blue-300'
                    }`}
                  >
                    <h3 className="font-semibold text-gray-800 dark:text-white mb-2">
                      {trend.title}
                    </h3>
                    
                    {trend.description && (
                      <p className="text-sm text-gray-600 dark:text-gray-400 mb-3">
                        {trend.description}
                      </p>
                    )}
                    
                    <div className="flex items-center gap-4 text-sm text-gray-600 dark:text-gray-400 mb-2">
                      <span className="flex items-center">
                        <span className="mr-1">👥</span>
                        {trend.engagement.toLocaleString()}
                      </span>
                      <span className="flex items-center">
                        <span className="mr-1">📱</span>
                        {trend.platform}
                      </span>
                    </div>
                    
                    {trend.reference && (
                      <div className="text-xs text-blue-600 dark:text-blue-400 mb-2 flex items-center gap-1">
                        <span>🔥</span>
                        <span>{trend.reference}</span>
                      </div>
                    )}
                    
                    {trend.author && (
                      <p className="text-xs text-gray-600 dark:text-gray-400 mb-1">
                        ✍️ Autor: <span className="font-medium">{trend.author}</span>
                      </p>
                    )}
                    
                    {trend.date && (
                      <p className="text-xs text-gray-600 dark:text-gray-400 mb-1">
                        📅 Fecha: {trend.date}
                      </p>
                    )}
                    
                    {trend.url && (
                      <a 
                        href={trend.url} 
                        target="_blank" 
                        rel="noopener noreferrer"
                        onClick={(e) => e.stopPropagation()}
                        className="text-xs text-indigo-600 dark:text-indigo-400 hover:underline inline-flex items-center gap-1 mb-2"
                      >
                        🔗 Ver fuente original
                      </a>
                    )}
                    
                    <div className="mt-2 flex flex-wrap gap-2">
                      {trend.keywords.map((keyword, idx) => (
                        <span
                          key={idx}
                          className="text-xs bg-blue-100 dark:bg-blue-900/30 text-blue-700 dark:text-blue-300 px-2 py-1 rounded"
                        >
                          {keyword}
                        </span>
                      ))}
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>

          {/* Panel de Generación */}
          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-6">
            <h2 className="text-2xl font-bold text-gray-800 dark:text-white mb-6 flex items-center">
              <BookOpen className="w-6 h-6 mr-2 text-blue-500" />
              Generar Artículo
            </h2>

            {!selectedTrend && !customTopic ? (
              <div className="text-center py-12 text-gray-500">
                <Sparkles className="w-16 h-16 mx-auto mb-4 opacity-50" />
                <p>Selecciona una tendencia o escribe un tema</p>
              </div>
            ) : (
              <>
                <div className="mb-6 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg">
                  <p className="text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                    Tema seleccionado:
                  </p>
                  <p className="text-gray-800 dark:text-white font-semibold">
                    {customTopic || selectedTrend?.title}
                  </p>
                </div>

                <button
                  onClick={generateArticle}
                  disabled={generating}
                  className="w-full bg-blue-500 text-white px-6 py-3 rounded-lg hover:bg-blue-600 disabled:opacity-50 font-medium flex items-center justify-center"
                >
                  <Sparkles className="w-5 h-5 mr-2" />
                  {generating ? 'Generando Artículo...' : 'Generar Artículo con IA'}
                </button>

                {generatedContent && (
                  <div className="mt-6 space-y-6 max-h-[500px] overflow-y-auto">
                    {generatedContent.title && (
                      <div>
                        <h3 className="text-2xl font-bold text-gray-800 dark:text-white mb-2">
                          {generatedContent.title}
                        </h3>
                        {generatedContent.subtitle && (
                          <p className="text-gray-600 dark:text-gray-400 italic">
                            {generatedContent.subtitle}
                          </p>
                        )}
                      </div>
                    )}

                    {generatedContent.sections && generatedContent.sections.map((section, idx) => (
                      <div key={idx} className="border-l-4 border-blue-500 pl-4">
                        <h4 className="text-lg font-bold text-gray-800 dark:text-white mb-2">
                          {section.heading}
                        </h4>
                        <p className="text-gray-700 dark:text-gray-300 whitespace-pre-wrap">
                          {section.content}
                        </p>
                        {section.code_example && (
                          <pre className="mt-2 p-3 bg-gray-900 text-green-400 rounded text-sm overflow-x-auto">
                            {section.code_example}
                          </pre>
                        )}
                      </div>
                    ))}

                    {generatedContent.conclusion && (
                      <div className="border-t pt-4">
                        <h4 className="text-lg font-bold text-gray-800 dark:text-white mb-2">
                          Conclusión
                        </h4>
                        <p className="text-gray-700 dark:text-gray-300">
                          {generatedContent.conclusion}
                        </p>
                      </div>
                    )}

                    {generatedContent.tags && (
                      <div className="flex flex-wrap gap-2">
                        {generatedContent.tags.map((tag, idx) => (
                          <span
                            key={idx}
                            className="text-sm bg-blue-100 dark:bg-blue-900/30 text-blue-700 dark:text-blue-300 px-3 py-1 rounded-full"
                          >
                            #{tag}
                          </span>
                        ))}
                      </div>
                    )}

                    {generatedContent.raw_response && (
                      <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg">
                        <pre className="text-sm text-gray-700 dark:text-gray-300 whitespace-pre-wrap">
                          {generatedContent.raw_response}
                        </pre>
                      </div>
                    )}
                  </div>
                )}
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
