import os
from typing import List
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from state import AgentState
from vectorstore_client import buscar_trechos

class CriticoOutput(BaseModel):
    aprovado: bool = Field(description="True se o dossiê está aprovado e não contém erros. False caso contrário.")
    criticas: List[str] = Field(description="Lista de críticas pontuais se o rascunho for reprovado.")
    nova_busca: List[str] = Field(description="Sugestões de novas queries de pesquisa para suprir as críticas encontradas.")

def no_critico(state: AgentState) -> dict:
    """Audita o rascunho do dossiê buscando contradições e falta de fontes."""
    rascunho = state.get("dossie_rascunho", [])
    
    if not rascunho:
        return {"aprovado": False, "criticas": ["Rascunho vazio."], "plano_busca": []}

    criticas_heuristicas = []
    for secao in rascunho:
        if not secao.get("fontes"):
            criticas_heuristicas.append(f"Seção '{secao.get('titulo')}' não possui fontes e precisa ser reescrita ou removida.")
        else:
            for fonte in secao["fontes"]:
                if not fonte.get("url") or str(fonte.get("url")).strip() == "":
                    criticas_heuristicas.append(f"Seção '{secao.get('titulo')}' possui afirmação com fonte vazia (URL não informada).")

    if criticas_heuristicas:
        return {
            "aprovado": False,
            "criticas": criticas_heuristicas,
            "plano_busca": ["pesquisar evidências confiáveis para seções não suportadas"],
            "iteracao": state.get("iteracao", 0) + 1
        }

    contexto_investigacao = ""
    for sec in rascunho:
        trechos = buscar_trechos(sec.get("conteudo", "")[:500], n_results=2)
        if trechos:
            contexto_investigacao += f"Evidências para '{sec.get('titulo')}': " + " | ".join(trechos) + "\n"

    dossie_texto = ""
    for sec in rascunho:
        dossie_texto += f"\n--- {sec.get('titulo')} ---\nConteúdo: {sec.get('conteudo')}\nFontes: {len(sec.get('fontes', []))} citadas."

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Você é um auditor rigoroso de due diligence. Sua tarefa é avaliar o Rascunho de Dossiê "
                   "comparando-o com as Evidências do Banco de Dados. "
                   "Reprove (aprovado=False) se:\n"
                   "- Houver alguma contradição clara entre o rascunho e as evidências.\n"
                   "- O texto parecer genérico e sem embasamento.\n"
                   "Se reprovar, forneça as críticas detalhadas e uma lista de novas queries para suprir a lacuna.\n\n"
                   "Evidências Originais (Vectorstore):\n{evidencias}"),
        ("user", "Rascunho de Dossiê a ser auditado:\n{dossie}")
    ])
    
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "sua_chave_aqui":
        return {"aprovado": True, "criticas": [], "plano_busca": [], "iteracao": state.get("iteracao", 0) + 1}

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    llm_estruturado = llm.with_structured_output(CriticoOutput)
    
    chain = prompt | llm_estruturado
    
    resultado = chain.invoke({
        "evidencias": contexto_investigacao,
        "dossie": dossie_texto
    })
    
    novo_plano = resultado.nova_busca if not resultado.aprovado else []
    
    return {
        "aprovado": resultado.aprovado,
        "criticas": resultado.criticas,
        "plano_busca": novo_plano,
        "iteracao": state.get("iteracao", 0) + 1
    }
