import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from state import Fonte, SecaoDossie, AgentState

def test_state_creation():
    fonte: Fonte = {
        "url": "http://example.com",
        "trecho": "Exemplo de trecho",
        "data_publicacao": "2023-10-01"
    }

    secao: SecaoDossie = {
        "titulo": "Visão Geral",
        "conteudo": "Conteúdo da visão geral.",
        "fontes": [fonte],
        "confianca": "alta"
    }

    estado: AgentState = {
        "empresa": "Empresa Teste",
        "objetivo": "avaliar investimento",
        "plano_busca": ["query 1", "query 2"],
        "resultados_brutos": [{"teste": "valor"}],
        "dossie_rascunho": [secao],
        "criticas": [],
        "iteracao": 0,
        "max_iteracoes": 3,
        "aprovado": False
    }

    assert estado["empresa"] == "Empresa Teste"
    assert estado["dossie_rascunho"][0]["confianca"] == "alta"
    assert estado["dossie_rascunho"][0]["fontes"][0]["url"] == "http://example.com"
    print("Teste de criação de estado concluído com sucesso!")

if __name__ == "__main__":
    test_state_creation()
