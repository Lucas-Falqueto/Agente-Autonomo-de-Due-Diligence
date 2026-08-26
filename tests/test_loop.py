import sys
import os
import asyncio
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from graph.workflow import workflow
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from dotenv import load_dotenv

async def test_workflow():
    load_dotenv()
    
    estado_inicial = {
        "empresa": "TechCorp S/A",
        "objetivo": "avaliar investimento",
        "iteracao": 0,
        "max_iteracoes": 3,
        "resultados_brutos": [],
        "dossie_rascunho": [],
        "criticas": [],
        "plano_busca": [],
        "aprovado": False,
        "dossie_final": ""
    }
    
    config = {"configurable": {"thread_id": "teste-local-1"}}
    
    print("Iniciando fluxo do LangGraph com persistencia SQLite...")
    
    # Execução do grafo inteiro com memória assíncrona
    async with AsyncSqliteSaver.from_conn_string("checkpoints.sqlite") as memory:
        app = workflow.compile(checkpointer=memory)
        async for output in app.astream(estado_inicial, config=config):
            for node_name, state in output.items():
                print(f"\n--- No executado: {node_name} ---")
                if "iteracao" in state:
                    print(f"Iteracao atual: {state['iteracao']}")
                if node_name == "critico":
                    print(f"Aprovado pelo critico? {state.get('aprovado')}")
                if node_name == "finalizador":
                    print(f"\nDossie Final Gerado ({len(state.get('dossie_final', ''))} caracteres)")
    
    print("\nFluxo finalizado com sucesso!")

if __name__ == "__main__":
    asyncio.run(test_workflow())
