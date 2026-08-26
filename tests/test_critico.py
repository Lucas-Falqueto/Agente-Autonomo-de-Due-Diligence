import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from nodes.critico import no_critico
from state import AgentState
from dotenv import load_dotenv

def test_critico_reprova_falta_fonte():
    load_dotenv()
    
    # Dossiê rascunho faltando URL em uma das fontes
    estado_inicial: AgentState = {
        "empresa": "TechCorp S/A",
        "objetivo": "avaliar como fornecedor",
        "plano_busca": [],
        "resultados_brutos": [],
        "dossie_rascunho": [
            {
                "titulo": "Visão Geral",
                "conteudo": "A TechCorp faliu em 2024.",
                "fontes": [
                    {
                        "url": "", # Fonte propositalmente vazia
                        "trecho": "Falência reportada."
                    }
                ],
                "confianca": "alta"
            }
        ],
        "criticas": [],
        "iteracao": 0,
        "max_iteracoes": 3,
        "aprovado": False
    }
    
    print("Testando Critico (Cenario: Falta de Fonte)...")
    novo_estado = no_critico(estado_inicial)
    
    print(f"Aprovado: {novo_estado['aprovado']}")
    print(f"Criticas: {novo_estado['criticas']}")
    
    assert novo_estado["aprovado"] == False
    assert len(novo_estado["criticas"]) > 0
    print("Teste concluido: o no identificou corretamente o erro sem nem chamar o LLM.")

if __name__ == "__main__":
    test_critico_reprova_falta_fonte()
