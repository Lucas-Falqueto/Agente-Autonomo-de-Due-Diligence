import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from nodes.sintetizador import no_sintetizador
from state import AgentState
from dotenv import load_dotenv

def test_no_sintetizador():
    load_dotenv()
    
    estado_inicial: AgentState = {
        "empresa": "TechCorp S/A",
        "objetivo": "avaliar como fornecedor de software",
        "plano_busca": [],
        "resultados_brutos": [
            {
                "query": "Notícias TechCorp",
                "url": "http://noticias.com/techcorp-lucro",
                "trecho": "A TechCorp S/A dobrou seu lucro em 2025 focado em IA."
            },
            {
                "query": "Riscos TechCorp",
                "url": "http://reclame.com/techcorp",
                "trecho": "Funcionários reclamam de excesso de carga horária na TechCorp."
            }
        ],
        "dossie_rascunho": [],
        "criticas": [],
        "iteracao": 0,
        "max_iteracoes": 3,
        "aprovado": False
    }
    
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "sua_chave_aqui":
        print("PULADO: OPENAI_API_KEY nao configurada no .env. Execucao de fallback (mock).")
        
    print("Rodando no sintetizador...")
    novo_estado = no_sintetizador(estado_inicial)
    
    rascunho = novo_estado["dossie_rascunho"]
    print(f"\nSecoes geradas: {len(rascunho)}")
    for sec in rascunho:
        print(f"\n--- {sec['titulo']} ({sec['confianca']}) ---")
        print(f"{sec['conteudo']}")
        print("Fontes:")
        for f in sec['fontes']:
            print(f"- {f.get('url')}")
            
    assert isinstance(rascunho, list)
    if os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "sua_chave_aqui":
        assert len(rascunho) >= 1

if __name__ == "__main__":
    test_no_sintetizador()
