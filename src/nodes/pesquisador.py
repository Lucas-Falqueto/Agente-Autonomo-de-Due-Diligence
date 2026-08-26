import asyncio
from typing import List, Dict, Any
from state import AgentState
from tools.busca import buscar_na_web
from tools.scraping import extrair_texto_url
from vectorstore_client import salvar_resultado

async def _processar_query(query: str) -> List[Dict[str, Any]]:
    resultados_busca = buscar_na_web(query, max_results=2)
    processados = []
    
    for res in resultados_busca:
        url = res.get("url", "")
        trecho = res.get("content", "")
        
        metadados = {"url": url, "query": query}
        salvar_resultado(texto=trecho, metadados=metadados)
        
        processados.append({
            "url": url,
            "trecho": trecho,
            "query": query
        })
    return processados

async def no_pesquisador(state: AgentState) -> dict:
    """Nó que executa as buscas planejadas."""
    plano = state.get("plano_busca", [])
    resultados_brutos = state.get("resultados_brutos", [])
    
    tasks = [_processar_query(q) for q in plano]
    if tasks:
        resultados = await asyncio.gather(*tasks)
    else:
        resultados = []
    
    novos_resultados = [item for sublist in resultados for item in sublist]
    resultados_brutos.extend(novos_resultados)
    
    return {"resultados_brutos": resultados_brutos}
