import sys
import os
import asyncio
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from nodes.pesquisador import no_pesquisador
from state import AgentState
from dotenv import load_dotenv

async def run_test():
    load_dotenv()
    
    estado_inicial: AgentState = {
        "empresa": "TechCorp S/A",
        "objetivo": "avaliar como fornecedor",
        "plano_busca": ["Noticias recentes TechCorp", "Financeiro TechCorp"],
        "resultados_brutos": [],
        "dossie_rascunho": [],
        "criticas": [],
        "iteracao": 0,
        "max_iteracoes": 3,
        "aprovado": False
    }
    
    print("Rodando no pesquisador...")
    novo_estado = await no_pesquisador(estado_inicial)
    
    resultados = novo_estado["resultados_brutos"]
    print(f"\nResultados brutos obtidos: {len(resultados)}")
    for res in resultados:
        print(f"- {res['query']}: {res['url']} (trecho: {res['trecho'][:50]}...)")
        
    assert len(resultados) > 0
    print("\nTeste do pesquisador concluido com sucesso!")

if __name__ == "__main__":
    asyncio.run(run_test())
