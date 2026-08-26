import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from nodes.planejador import no_planejador
from state import AgentState
from dotenv import load_dotenv

def test_no_planejador():
    load_dotenv()
    
    estado_inicial: AgentState = {
        "empresa": "TechCorp S/A",
        "objetivo": "avaliar como fornecedor de software",
        "plano_busca": [],
        "resultados_brutos": [],
        "dossie_rascunho": [],
        "criticas": [],
        "iteracao": 0,
        "max_iteracoes": 3,
        "aprovado": False
    }
    
    # Verifica se a chave existe antes de rodar o LLM
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "sua_chave_aqui":
        print("PULADO: OPENAI_API_KEY nao configurada no .env. Nao eh possivel rodar o teste real do planejador.")
        return

    print("Rodando no planejador com gpt-4o-mini...")
    novo_estado = no_planejador(estado_inicial)
    
    print("\nPlano de busca gerado:")
    for query in novo_estado["plano_busca"]:
        print(f"- {query}")
        
    assert isinstance(novo_estado["plano_busca"], list)
    assert len(novo_estado["plano_busca"]) >= 4

if __name__ == "__main__":
    test_no_planejador()
