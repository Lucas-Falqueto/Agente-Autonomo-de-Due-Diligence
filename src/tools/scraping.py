import requests
from bs4 import BeautifulSoup

def extrair_texto_url(url: str) -> str:
    """Extrai texto limpo de uma página da web (scraping leve)."""
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Remove scripts e estilos
        for script_or_style in soup(["script", "style"]):
            script_or_style.extract()
            
        texto = soup.get_text(separator=" ", strip=True)
        return texto[:5000]  # Limita para não estourar contexto do LLM
    except Exception as e:
        return f"Erro ao acessar {url}: {str(e)}"
