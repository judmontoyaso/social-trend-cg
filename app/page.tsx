'use client';

import Link from 'next/link';
import { PawPrint, User, TrendingUp } from 'lucide-react';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800">
      <div className="container mx-auto px-4 py-16">
        <div className="text-center mb-16">
          <TrendingUp className="w-20 h-20 mx-auto mb-6 text-indigo-600" />
          <h1 className="text-5xl font-bold mb-4 text-gray-800 dark:text-white">
            Social Trends AI Content Generator
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
            Genera contenido estratégico basado en tendencias para redes sociales
            usando inteligencia artificial
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto">
          {/* Módulo Pet Treats */}
          <Link href="/pet-treats">
            <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-xl p-8 hover:shadow-2xl transition-all cursor-pointer transform hover:scale-105">
              <div className="flex items-center mb-6">
                <PawPrint className="w-12 h-12 text-orange-500 mr-4" />
                <h2 className="text-3xl font-bold text-gray-800 dark:text-white">
                  Pet Treats
                </h2>
              </div>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                Genera contenido para tu marca de galletas para perros basado en
                tendencias de redes sociales.
              </p>
              <ul className="space-y-2 text-sm text-gray-600 dark:text-gray-400">
                <li>✓ Análisis de tendencias en redes sociales</li>
                <li>✓ Ideas para Reels de Instagram</li>
                <li>✓ Carruseles educativos</li>
                <li>✓ Posts con copywriting optimizado</li>
              </ul>
            </div>
          </Link>

          {/* Módulo Personal Brand */}
          <Link href="/personal-brand">
            <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-xl p-8 hover:shadow-2xl transition-all cursor-pointer transform hover:scale-105">
              <div className="flex items-center mb-6">
                <User className="w-12 h-12 text-blue-500 mr-4" />
                <h2 className="text-3xl font-bold text-gray-800 dark:text-white">
                  Personal Brand
                </h2>
              </div>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                Crea artículos técnicos para LinkedIn, Medium y Dev.to para
                posicionar tu marca personal.
              </p>
              <ul className="space-y-2 text-sm text-gray-600 dark:text-gray-400">
                <li>✓ Ingeniería y análisis de datos</li>
                <li>✓ Machine Learning e IA</li>
                <li>✓ Cloud e infraestructura</li>
                <li>✓ Ingeniería biológica</li>
              </ul>
            </div>
          </Link>
        </div>

        <div className="mt-16 text-center text-gray-500 dark:text-gray-400">
          <p className="text-sm">
            Powered by Gemini AI • Web Scraping • Next.js 14
          </p>
        </div>
      </div>
    </div>
  );
}
