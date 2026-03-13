"""
Wikipedia scraper to extract article content
"""
import requests
from bs4 import BeautifulSoup
from typing import Tuple

class WikipediaScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def scrape(self, url: str) -> Tuple[str, str]:
        """
        Scrape Wikipedia article and return title and content
        
        Args:
            url: Wikipedia article URL
            
        Returns:
            Tuple of (title, content)
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract title
            title = soup.find('h1', {'id': 'firstHeading'})
            title_text = title.get_text().strip() if title else "Unknown Article"
            
            # Extract main content
            content_div = soup.find('div', {'id': 'mw-content-text'})
            
            if not content_div:
                raise ValueError("Could not find article content")
            
            # Find all paragraphs in the article
            paragraphs = content_div.find_all('p', recursive=True)
            
            # Clean and combine paragraphs
            content_parts = []
            for para in paragraphs:
                text = para.get_text().strip()
                # Skip empty paragraphs or very short ones
                if len(text) > 50:
                    # Remove citation brackets
                    text = self._clean_text(text)
                    content_parts.append(text)
            
            content = '\n\n'.join(content_parts)
            
            # Limit content length (first 5000 characters for efficiency)
            if len(content) > 5000:
                content = content[:5000]
            
            return title_text, content
            
        except requests.RequestException as e:
            raise ValueError(f"Failed to fetch Wikipedia article: {str(e)}")
        except Exception as e:
            raise ValueError(f"Failed to parse Wikipedia article: {str(e)}")
    
    def _clean_text(self, text: str) -> str:
        """Remove citation brackets and extra whitespace"""
        import re
        # Remove citation brackets like [1], [2], [citation needed]
        text = re.sub(r'\[\d+\]', '', text)
        text = re.sub(r'\[citation needed\]', '', text)
        text = re.sub(r'\[.*?\]', '', text)
        # Remove extra whitespace
        text = ' '.join(text.split())
        return text