"""
Web scraping real de fuentes verificadas para obtener tendencias actuales
"""
import aiohttp
import asyncio
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import logging
from typing import List, Dict
import re

logger = logging.getLogger(__name__)


class RealWebScraper:
    """Scraper que obtiene tendencias de fuentes reales y verificadas"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    async def search_tech_trends(self, topic: str) -> List[Dict]:
        """Busca tendencias técnicas en fuentes reales"""
        trends = []
        
        # 1. Hacker News - API pública
        hn_trends = await self._search_hackernews(topic)
        trends.extend(hn_trends)
        
        # 2. GitHub Trending - Scraping
        gh_trends = await self._search_github_trending(topic)
        trends.extend(gh_trends)
        
        # 3. Dev.to - API pública
        devto_trends = await self._search_devto(topic)
        trends.extend(devto_trends)
        
        # 4. Reddit - API pública (sin auth)
        reddit_trends = await self._search_reddit(topic)
        trends.extend(reddit_trends)
        
        return trends[:12]  # Limitar a 12 tendencias
    
    async def search_pet_trends(self, topic: str) -> List[Dict]:
        """Busca tendencias de mascotas en redes sociales"""
        trends = []
        
        # Para redes sociales necesitarías APIs con autenticación
        # Aquí implementamos búsqueda en fuentes públicas
        
        # Reddit para mascotas
        reddit_trends = await self._search_reddit_pets(topic)
        trends.extend(reddit_trends)
        
        return trends[:12]
    
    async def _search_hackernews(self, topic: str) -> List[Dict]:
        """Busca en Hacker News API"""
        try:
            async with aiohttp.ClientSession() as session:
                # Buscar en Algolia HN Search API
                search_url = f"https://hn.algolia.com/api/v1/search?query={topic}&tags=story&hitsPerPage=5"
                
                async with session.get(search_url, timeout=10) as response:
                    if response.status == 200:
                        data = await response.json()
                        trends = []
                        
                        for idx, hit in enumerate(data.get('hits', [])[:5]):
                            trend = {
                                "id": idx + 1,
                                "title": hit.get('title', ''),
                                "author": hit.get('author', 'Unknown'),
                                "date": hit.get('created_at', '')[:10] if hit.get('created_at') else datetime.now().strftime('%Y-%m-%d'),
                                "engagement": hit.get('points', 0),
                                "platform": "Hacker News",
                                "url": hit.get('url') or f"https://news.ycombinator.com/item?id={hit.get('objectID')}",
                                "keywords": [topic],
                                "description": f"{hit.get('points', 0)} points, {hit.get('num_comments', 0)} comments",
                                "reference": f"Trending on HN with {hit.get('points', 0)} upvotes",
                                "sentiment": "technical"
                            }
                            trends.append(trend)
                        
                        logger.info(f"Found {len(trends)} trends from Hacker News")
                        return trends
        except Exception as e:
            logger.error(f"Error searching Hacker News: {str(e)}")
        
        return []
    
    async def _search_github_trending(self, topic: str) -> List[Dict]:
        """Busca repositorios trending en GitHub"""
        try:
            async with aiohttp.ClientSession() as session:
                # GitHub trending no tiene API oficial, usar scraping suave
                url = f"https://github.com/trending?spoken_language_code=en"
                
                async with session.get(url, headers=self.headers, timeout=10) as response:
                    if response.status == 200:
                        html = await response.text()
                        soup = BeautifulSoup(html, 'html.parser')
                        
                        trends = []
                        repos = soup.find_all('article', class_='Box-row')[:3]
                        
                        for idx, repo in enumerate(repos):
                            try:
                                h2 = repo.find('h2')
                                if not h2:
                                    continue
                                    
                                repo_link = h2.find('a')
                                if not repo_link:
                                    continue
                                
                                repo_name = repo_link.get('href', '').strip('/')
                                stars_elem = repo.find('span', class_='d-inline-block float-sm-right')
                                stars = 0
                                
                                if stars_elem:
                                    stars_text = stars_elem.get_text(strip=True).replace(',', '')
                                    stars_match = re.search(r'(\d+)', stars_text)
                                    if stars_match:
                                        stars = int(stars_match.group(1))
                                
                                description_elem = repo.find('p')
                                description = description_elem.get_text(strip=True) if description_elem else "Trending repository"
                                
                                # Solo incluir si tiene relación con el topic
                                if topic.lower() in repo_name.lower() or topic.lower() in description.lower():
                                    trend = {
                                        "id": idx + 100,
                                        "title": f"GitHub: {repo_name}",
                                        "author": repo_name.split('/')[0] if '/' in repo_name else 'Unknown',
                                        "date": datetime.now().strftime('%Y-%m-%d'),
                                        "engagement": stars,
                                        "platform": "GitHub",
                                        "url": f"https://github.com/{repo_name}",
                                        "keywords": [topic, "open-source"],
                                        "description": description[:200],
                                        "reference": f"Trending today with {stars} stars this week",
                                        "sentiment": "technical"
                                    }
                                    trends.append(trend)
                            except Exception as e:
                                logger.error(f"Error parsing GitHub repo: {str(e)}")
                                continue
                        
                        logger.info(f"Found {len(trends)} trends from GitHub")
                        return trends
        except Exception as e:
            logger.error(f"Error searching GitHub: {str(e)}")
        
        return []
    
    async def _search_devto(self, topic: str) -> List[Dict]:
        """Busca artículos en Dev.to API"""
        try:
            async with aiohttp.ClientSession() as session:
                url = f"https://dev.to/api/articles?tag={topic}&per_page=5"
                
                async with session.get(url, timeout=10) as response:
                    if response.status == 200:
                        articles = await response.json()
                        trends = []
                        
                        for idx, article in enumerate(articles[:5]):
                            trend = {
                                "id": idx + 200,
                                "title": article.get('title', ''),
                                "author": article.get('user', {}).get('name', 'Unknown'),
                                "date": article.get('published_at', '')[:10] if article.get('published_at') else datetime.now().strftime('%Y-%m-%d'),
                                "engagement": article.get('public_reactions_count', 0),
                                "platform": "Dev.to",
                                "url": article.get('url', ''),
                                "keywords": article.get('tag_list', [topic]),
                                "description": article.get('description', '')[:200],
                                "reference": f"{article.get('public_reactions_count', 0)} reactions, {article.get('comments_count', 0)} comments",
                                "sentiment": "technical"
                            }
                            trends.append(trend)
                        
                        logger.info(f"Found {len(trends)} trends from Dev.to")
                        return trends
        except Exception as e:
            logger.error(f"Error searching Dev.to: {str(e)}")
        
        return []
    
    async def _search_reddit(self, topic: str) -> List[Dict]:
        """Busca posts en Reddit (sin autenticación)"""
        try:
            async with aiohttp.ClientSession() as session:
                # Buscar en r/programming
                url = f"https://www.reddit.com/r/programming/search.json?q={topic}&sort=hot&limit=3&t=month"
                
                async with session.get(url, headers=self.headers, timeout=10) as response:
                    if response.status == 200:
                        data = await response.json()
                        trends = []
                        
                        posts = data.get('data', {}).get('children', [])
                        for idx, post_data in enumerate(posts[:3]):
                            post = post_data.get('data', {})
                            
                            trend = {
                                "id": idx + 300,
                                "title": post.get('title', ''),
                                "author": post.get('author', 'Unknown'),
                                "date": datetime.fromtimestamp(post.get('created_utc', 0)).strftime('%Y-%m-%d'),
                                "engagement": post.get('score', 0),
                                "platform": "Reddit",
                                "url": f"https://reddit.com{post.get('permalink', '')}",
                                "keywords": [topic, "programming"],
                                "description": post.get('selftext', '')[:200] if post.get('selftext') else f"{post.get('num_comments', 0)} comments discussing this topic",
                                "reference": f"{post.get('score', 0)} upvotes, {post.get('num_comments', 0)} comments",
                                "sentiment": "discussion"
                            }
                            trends.append(trend)
                        
                        logger.info(f"Found {len(trends)} trends from Reddit")
                        return trends
        except Exception as e:
            logger.error(f"Error searching Reddit: {str(e)}")
        
        return []
    
    async def _search_reddit_pets(self, topic: str) -> List[Dict]:
        """Busca posts sobre mascotas en Reddit"""
        try:
            async with aiohttp.ClientSession() as session:
                # Buscar en r/dogs
                url = f"https://www.reddit.com/r/dogs/search.json?q={topic}&sort=hot&limit=5&t=month"
                
                async with session.get(url, headers=self.headers, timeout=10) as response:
                    if response.status == 200:
                        data = await response.json()
                        trends = []
                        
                        posts = data.get('data', {}).get('children', [])
                        for idx, post_data in enumerate(posts[:5]):
                            post = post_data.get('data', {})
                            
                            trend = {
                                "id": idx + 400,
                                "title": post.get('title', ''),
                                "author": post.get('author', 'Unknown'),
                                "date": datetime.fromtimestamp(post.get('created_utc', 0)).strftime('%Y-%m-%d'),
                                "engagement": post.get('score', 0),
                                "platform": "Reddit r/dogs",
                                "url": f"https://reddit.com{post.get('permalink', '')}",
                                "keywords": [topic, "dogs"],
                                "description": post.get('selftext', '')[:200] if post.get('selftext') else f"Popular discussion with {post.get('num_comments', 0)} comments",
                                "reference": f"{post.get('score', 0)} upvotes from dog owners",
                                "business_angle": "Use this trending topic to create educational content about dog health and treats",
                                "sentiment": "positive"
                            }
                            trends.append(trend)
                        
                        logger.info(f"Found {len(trends)} pet trends from Reddit")
                        return trends
        except Exception as e:
            logger.error(f"Error searching Reddit pets: {str(e)}")
        
        return []


# Instancia global
web_scraper = RealWebScraper()


async def search_real_web_trends(topic: str, category: str) -> List[Dict]:
    """
    Función principal para buscar tendencias reales en la web
    """
    try:
        if category == "personal-brand":
            trends = await web_scraper.search_tech_trends(topic)
        else:  # pet-treats
            trends = await web_scraper.search_pet_trends(topic)
        
        if not trends:
            logger.warning(f"No trends found for topic: {topic}")
            return [{
                "id": 1,
                "title": f"No se encontraron tendencias sobre: {topic}",
                "author": "System",
                "date": datetime.now().strftime('%Y-%m-%d'),
                "engagement": 0,
                "platform": "System",
                "url": "",
                "keywords": [topic],
                "description": "Intenta con otro tema relacionado o verifica tu conexión a internet.",
                "reference": "Sin resultados",
                "sentiment": "neutral"
            }]
        
        return trends
        
    except Exception as e:
        logger.error(f"Error in web search: {str(e)}")
        return [{
            "id": 1,
            "title": f"Error buscando: {topic}",
            "author": "System",
            "date": datetime.now().strftime('%Y-%m-%d'),
            "engagement": 0,
            "platform": "System",
            "url": "",
            "keywords": [topic],
            "description": str(e),
            "reference": "Error del sistema",
            "sentiment": "error"
        }]
