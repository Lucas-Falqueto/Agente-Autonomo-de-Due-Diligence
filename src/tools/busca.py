import os
from langchain_community.tools.tavily_search import TavilySearchResults

def buscar_na_web(query: str, max_results: int = 3) -> list:
    """Usa Tavily para buscar informações na web."""
    # Tavily já busca automaticamente a variável de ambiente TAVILY_API_KEY
    if not os.getenv("TAVILY_API_KEY") or os.getenv("TAVILY_API_KEY") == "sua_chave_aqui":
        return [{"url": "http://mock.com", "content": f"Resultado mockado para: {query}"}]

    search = TavilySearchResults(max_results=max_results)
    resultados = search.invoke({"query": query})
    return resultados
