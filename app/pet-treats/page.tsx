'use client';

import { useState } from 'react';
import Link from 'next/link';
import { ArrowLeft, PawPrint, Search, Sparkles, TrendingUp } from 'lucide-react';

interface Trend {
  id: number;
  title: string;
  engagement: number;
  platform: string;
  keywords: string[];
  sentiment: string;
  description?: string;
  reference?: string;
  business_angle?: string;
  author?: string;
  date?: string;
  url?: string;
}

interface GeneratedContent {
  content_type?: string;
  hook?: string;
  concept?: string;
  script?: string[];
  visual_suggestions?: string[];
  music_style?: string;
  duration?: string;
  cta?: string;
  hashtags?: string[];
  title?: string;
  slides?: any[];
  caption?: string;
  image_concept?: string;
  body?: string;
}

export default function PetTreats() {
  const [trends, setTrends] = useState<Trend[]>([]);
  const [loading, setLoading] = useState(false);
  const [selectedTrend, setSelectedTrend] = useState<Trend | null>(null);
  const [contentType, setContentType] = useState<'reel' | 'carousel' | 'post'>('reel');
  const [generatedContent, setGeneratedContent] = useState<GeneratedContent | null>(null);
  const [generating, setGenerating] = useState(false);
  const [customTopic, setCustomTopic] = useState('');

  const fetchTrends = async () => {
    // REQUERIR tema para buscar
    if (!customTopic || customTopic.trim() === '') {
      alert('Por favor escribe un tema para buscar tendencias (ej: Salud dental canina, Entrenamient con premios)');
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
          category: 'pet-treats',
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

  const generateContent = async () => {
    if (!selectedTrend) return;

    setGenerating(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'}/api/generate-content`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          trend: selectedTrend.title,
          content_type: contentType,
          category: 'pet-treats',
          additional_context: `Engagement: ${selectedTrend.engagement}, Plataforma: ${selectedTrend.platform}`,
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

  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 to-amber-100 dark:from-gray-900 dark:to-gray-800">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="mb-8">
          <Link href="/" className="inline-flex items-center text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white mb-4">
            <ArrowLeft className="w-5 h-5 mr-2" />
            Volver al inicio
          </Link>
          <div className="flex items-center">
            <PawPrint className="w-12 h-12 text-orange-500 mr-4" />
            <div>
              <h1 className="text-4xl font-bold text-gray-800 dark:text-white">
                Pet Treats Content Generator
              </h1>
              <p className="text-gray-600 dark:text-gray-300 mt-2">
                Genera contenido para tu marca de galletas para perros
              </p>
            </div>
          </div>
        </div>

        <div className="grid lg:grid-cols-2 gap-8">
          {/* Panel de Tendencias */}
          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-6">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-2xl font-bold text-gray-800 dark:text-white flex items-center">
                <TrendingUp className="w-6 h-6 mr-2 text-orange-500" />
                Tendencias Actuales
              </h2>
              <button
                onClick={fetchTrends}
                disabled={loading}
                className="bg-orange-500 text-white px-4 py-2 rounded-lg hover:bg-orange-600 disabled:opacity-50 flex items-center"
              >
                <Search className="w-4 h-4 mr-2" />
                {loading ? 'Buscando...' : customTopic ? 'Buscar Tema' : 'Buscar Tendencias'}
              </button>
            </div>

            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Buscar tendencias sobre un tema específico:
              </label>
              <input
                type="text"
                value={customTopic}
                onChange={(e) => setCustomTopic(e.target.value)}
                onKeyPress={(e) => {
                  if (e.key === 'Enter' && customTopic) {
                    fetchTrends();
                  }
                }}
                placeholder="Ej: Salud dental canina, Premios naturales, Entrenamiento positivo..."
                className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-700 text-gray-800 dark:text-white"
              />
            </div>

            <div className="space-y-4 max-h-[600px] overflow-y-auto">
              {trends.length === 0 ? (
                <div className="text-center py-12 text-gray-500">
                  <TrendingUp className="w-16 h-16 mx-auto mb-4 opacity-50" />
                  <p className="font-medium mb-2">Escribe un tema para buscar tendencias reales</p>
                  <p className="text-sm">Ejemplos: Nutrición canina, Snacks saludables, Cuidado dental</p>
                </div>
              ) : (
                trends.map((trend) => (
                  <div
                    key={trend.id}
                    onClick={() => setSelectedTrend(trend)}
                    className={`p-4 border-2 rounded-lg cursor-pointer transition-all hover:shadow-md ${
                      selectedTrend?.id === trend.id
                        ? 'border-orange-500 bg-orange-50 dark:bg-orange-900/20'
                        : 'border-gray-200 dark:border-gray-700 hover:border-orange-300'
                    }`}
                  >
                    <h3 className="font-semibold text-gray-800 dark:text-white mb-2">
                      {trend.title}
                    </h3>
                    
                    {trend.description && (
                      <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">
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
                      <div className="text-xs text-orange-600 dark:text-orange-400 mb-2 flex items-center gap-1">
                        <span>🔥</span>
                        <span className="font-medium">{trend.reference}</span>
                      </div>
                    )}
                    
                    {trend.author && (
                      <p className="text-xs text-gray-600 dark:text-gray-400 mb-1">
                        ✍️ Creador: <span className="font-medium">{trend.author}</span>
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
                    
                    {trend.business_angle && (
                      <div className="text-xs bg-green-50 dark:bg-green-900/20 text-green-700 dark:text-green-300 p-2 rounded mt-2 flex items-start gap-1">
                        <span className="mt-0.5">💡</span>
                        <span className="font-medium">{trend.business_angle}</span>
                      </div>
                    )}
                    
                    <div className="mt-3 flex flex-wrap gap-2">
                      {trend.keywords.map((keyword, idx) => (
                        <span
                          key={idx}
                          className="text-xs bg-orange-100 dark:bg-orange-900/30 text-orange-700 dark:text-orange-300 px-2 py-1 rounded"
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
              <Sparkles className="w-6 h-6 mr-2 text-orange-500" />
              Generar Contenido
            </h2>

            {!selectedTrend ? (
              <div className="text-center py-12 text-gray-500">
                <Sparkles className="w-16 h-16 mx-auto mb-4 opacity-50" />
                <p>Selecciona una tendencia para comenzar</p>
              </div>
            ) : (
              <>
                <div className="mb-6">
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">
                    Tipo de Contenido
                  </label>
                  <div className="grid grid-cols-3 gap-3">
                    {['reel', 'carousel', 'post'].map((type) => (
                      <button
                        key={type}
                        onClick={() => setContentType(type as any)}
                        className={`p-3 rounded-lg font-medium transition-all ${
                          contentType === type
                            ? 'bg-orange-500 text-white'
                            : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-200'
                        }`}
                      >
                        {type.charAt(0).toUpperCase() + type.slice(1)}
                      </button>
                    ))}
                  </div>
                </div>

                <button
                  onClick={generateContent}
                  disabled={generating}
                  className="w-full bg-orange-500 text-white px-6 py-3 rounded-lg hover:bg-orange-600 disabled:opacity-50 font-medium flex items-center justify-center"
                >
                  <Sparkles className="w-5 h-5 mr-2" />
                  {generating ? 'Generando...' : 'Generar Contenido con IA'}
                </button>

                {generatedContent && (
                  <div className="mt-6 space-y-4 max-h-[500px] overflow-y-auto">
                    <h3 className="font-bold text-2xl text-gray-800 dark:text-white mb-4 flex items-center">
                      <Sparkles className="w-6 h-6 mr-2 text-orange-500" />
                      Contenido Generado
                    </h3>

                    {/* Reel Content */}
                    {contentType === 'reel' && generatedContent.hook && (
                      <>
                        <div className="bg-orange-50 dark:bg-orange-900/20 p-4 rounded-lg border-l-4 border-orange-500">
                          <h4 className="font-bold text-orange-700 dark:text-orange-300 mb-2">🎯 Hook (3 primeros segundos)</h4>
                          <p className="text-gray-800 dark:text-white">{generatedContent.hook}</p>
                        </div>

                        {generatedContent.concept && (
                          <div className="bg-white dark:bg-gray-800 p-4 rounded-lg border border-gray-200 dark:border-gray-700">
                            <h4 className="font-bold text-gray-700 dark:text-gray-300 mb-2">💡 Concepto</h4>
                            <p className="text-gray-700 dark:text-gray-300">{generatedContent.concept}</p>
                          </div>
                        )}

                        {generatedContent.script && generatedContent.script.length > 0 && (
                          <div className="bg-white dark:bg-gray-800 p-4 rounded-lg border border-gray-200 dark:border-gray-700">
                            <h4 className="font-bold text-gray-700 dark:text-gray-300 mb-3">📝 Script</h4>
                            <ol className="space-y-2">
                              {generatedContent.script.map((line: string, idx: number) => (
                                <li key={idx} className="flex gap-3">
                                  <span className="text-orange-500 font-bold min-w-[24px]">{idx + 1}.</span>
                                  <span className="text-gray-700 dark:text-gray-300">{line}</span>
                                </li>
                              ))}
                            </ol>
                          </div>
                        )}

                        {generatedContent.visual_suggestions && generatedContent.visual_suggestions.length > 0 && (
                          <div className="bg-purple-50 dark:bg-purple-900/20 p-4 rounded-lg border-l-4 border-purple-500">
                            <h4 className="font-bold text-purple-700 dark:text-purple-300 mb-3">🎥 Sugerencias Visuales</h4>
                            <ul className="space-y-2">
                              {generatedContent.visual_suggestions.map((suggestion: string, idx: number) => (
                                <li key={idx} className="text-gray-700 dark:text-gray-300 flex gap-2">
                                  <span className="text-purple-500">▸</span>
                                  <span>{suggestion}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        )}

                        {generatedContent.music_style && (
                          <div className="bg-blue-50 dark:bg-blue-900/20 p-4 rounded-lg">
                            <h4 className="font-bold text-blue-700 dark:text-blue-300 mb-2">🎵 Estilo Musical</h4>
                            <p className="text-gray-700 dark:text-gray-300">{generatedContent.music_style}</p>
                          </div>
                        )}

                        {generatedContent.duration && (
                          <div className="bg-green-50 dark:bg-green-900/20 p-3 rounded-lg inline-block">
                            <span className="font-bold text-green-700 dark:text-green-300">⏱️ Duración: </span>
                            <span className="text-gray-700 dark:text-gray-300">{generatedContent.duration}</span>
                          </div>
                        )}

                        {generatedContent.cta && (
                          <div className="bg-orange-50 dark:bg-orange-900/20 p-4 rounded-lg border-l-4 border-orange-500">
                            <h4 className="font-bold text-orange-700 dark:text-orange-300 mb-2">📢 Call to Action</h4>
                            <p className="text-gray-800 dark:text-white font-medium">{generatedContent.cta}</p>
                          </div>
                        )}

                        {generatedContent.hashtags && generatedContent.hashtags.length > 0 && (
                          <div className="bg-white dark:bg-gray-800 p-4 rounded-lg border border-gray-200 dark:border-gray-700">
                            <h4 className="font-bold text-gray-700 dark:text-gray-300 mb-3"># Hashtags</h4>
                            <div className="flex flex-wrap gap-2">
                              {generatedContent.hashtags.map((tag: string, idx: number) => (
                                <span
                                  key={idx}
                                  className="bg-orange-100 dark:bg-orange-900/30 text-orange-700 dark:text-orange-300 px-3 py-1 rounded-full text-sm"
                                >
                                  {tag}
                                </span>
                              ))}
                            </div>
                          </div>
                        )}
                      </>
                    )}

                    {/* Carousel Content */}
                    {contentType === 'carousel' && generatedContent.title && (
                      <>
                        <div className="bg-orange-50 dark:bg-orange-900/20 p-4 rounded-lg border-l-4 border-orange-500">
                          <h4 className="font-bold text-2xl text-orange-700 dark:text-orange-300">{generatedContent.title}</h4>
                        </div>

                        {generatedContent.slides && generatedContent.slides.length > 0 && (
                          <div className="space-y-3">
                            {generatedContent.slides.map((slide: any, idx: number) => (
                              <div key={idx} className="bg-white dark:bg-gray-800 p-4 rounded-lg border-l-4 border-orange-500">
                                <div className="flex items-center gap-2 mb-2">
                                  <span className="bg-orange-500 text-white w-8 h-8 rounded-full flex items-center justify-center font-bold">
                                    {slide.slide_number}
                                  </span>
                                  <h5 className="font-bold text-gray-800 dark:text-white">{slide.title}</h5>
                                </div>
                                <p className="text-gray-700 dark:text-gray-300 mb-2">{slide.content}</p>
                                {slide.design_notes && (
                                  <p className="text-sm text-gray-500 dark:text-gray-400 italic">💡 {slide.design_notes}</p>
                                )}
                              </div>
                            ))}
                          </div>
                        )}

                        {generatedContent.caption && (
                          <div className="bg-white dark:bg-gray-800 p-4 rounded-lg border border-gray-200 dark:border-gray-700">
                            <h4 className="font-bold text-gray-700 dark:text-gray-300 mb-2">📝 Caption</h4>
                            <p className="text-gray-700 dark:text-gray-300 whitespace-pre-wrap">{generatedContent.caption}</p>
                          </div>
                        )}

                        {generatedContent.hashtags && generatedContent.hashtags.length > 0 && (
                          <div className="flex flex-wrap gap-2">
                            {generatedContent.hashtags.map((tag: string, idx: number) => (
                              <span
                                key={idx}
                                className="bg-orange-100 dark:bg-orange-900/30 text-orange-700 dark:text-orange-300 px-3 py-1 rounded-full text-sm"
                              >
                                {tag}
                              </span>
                            ))}
                          </div>
                        )}
                      </>
                    )}

                    {/* Post Content */}
                    {contentType === 'post' && (
                      <>
                        {generatedContent.image_concept && (
                          <div className="bg-purple-50 dark:bg-purple-900/20 p-4 rounded-lg border-l-4 border-purple-500">
                            <h4 className="font-bold text-purple-700 dark:text-purple-300 mb-2">🖼️ Concepto de Imagen</h4>
                            <p className="text-gray-700 dark:text-gray-300">{generatedContent.image_concept}</p>
                          </div>
                        )}

                        {generatedContent.hook && (
                          <div className="bg-orange-50 dark:bg-orange-900/20 p-4 rounded-lg">
                            <h4 className="font-bold text-orange-700 dark:text-orange-300 mb-2">🎯 Hook</h4>
                            <p className="text-gray-800 dark:text-white font-medium">{generatedContent.hook}</p>
                          </div>
                        )}

                        {generatedContent.body && (
                          <div className="bg-white dark:bg-gray-800 p-4 rounded-lg border border-gray-200 dark:border-gray-700">
                            <h4 className="font-bold text-gray-700 dark:text-gray-300 mb-2">📝 Contenido</h4>
                            <p className="text-gray-700 dark:text-gray-300 whitespace-pre-wrap">{generatedContent.body}</p>
                          </div>
                        )}

                        {generatedContent.caption && (
                          <div className="bg-white dark:bg-gray-800 p-4 rounded-lg border border-gray-200 dark:border-gray-700">
                            <h4 className="font-bold text-gray-700 dark:text-gray-300 mb-2">📝 Caption Completo</h4>
                            <p className="text-gray-700 dark:text-gray-300 whitespace-pre-wrap">{generatedContent.caption}</p>
                          </div>
                        )}

                        {generatedContent.cta && (
                          <div className="bg-orange-50 dark:bg-orange-900/20 p-4 rounded-lg border-l-4 border-orange-500">
                            <h4 className="font-bold text-orange-700 dark:text-orange-300 mb-2">📢 Call to Action</h4>
                            <p className="text-gray-800 dark:text-white font-medium">{generatedContent.cta}</p>
                          </div>
                        )}

                        {generatedContent.hashtags && generatedContent.hashtags.length > 0 && (
                          <div className="flex flex-wrap gap-2">
                            {generatedContent.hashtags.map((tag: string, idx: number) => (
                              <span
                                key={idx}
                                className="bg-orange-100 dark:bg-orange-900/30 text-orange-700 dark:text-orange-300 px-3 py-1 rounded-full text-sm"
                              >
                                {tag}
                              </span>
                            ))}
                          </div>
                        )}
                      </>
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
