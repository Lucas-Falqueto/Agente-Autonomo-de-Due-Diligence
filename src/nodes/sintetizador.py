import os
from typing import List, Literal, Optional
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from state import AgentState

class FonteOutput(BaseModel):
    url: str = Field(description="URL da fonte utilizada para esta afirmação.")
    trecho: str = Field(description="Citação ou trecho direto da fonte que sustenta a afirmação.")
    data_publicacao: Optional[str] = Field(None, description="Data de publicação da fonte, se disponível.")

class SecaoDossieOutput(BaseModel):
    titulo: str = Field(description="Título da seção (ex: Visão Geral, Notícias Recentes, Situação Financeira, Reputação/Funcionários, Red Flags).")
    conteudo: str = Field(description="Conteúdo em formato narrativo resumindo os dados encontrados.")
    fontes: List[FonteOutput] = Field(description="Lista de fontes citadas no conteúdo.")
    confianca: Literal["alta", "media", "baixa"] = Field(description="Grau de confiança nesta seção baseado na quantidade e coerência das fontes.")

class DossieRascunhoOutput(BaseModel):
    secoes: List[SecaoDossieOutput] = Field(description="Lista das seções que compõem o dossiê.")

def no_sintetizador(state: AgentState) -> dict:
    """Nó responsável por sintetizar resultados brutos em um dossiê."""
    empresa = state["empresa"]
    objetivo = state["objetivo"]
    resultados_brutos = state.get("resultados_brutos", [])
    
    if not resultados_brutos:
        return {"dossie_rascunho": []}

    contexto_str = ""
    for idx, res in enumerate(resultados_brutos):
        contexto_str += f"\n--- Resultado {idx+1} ---\n"
        contexto_str += f"Query: {res.get('query')}\n"
        contexto_str += f"URL: {res.get('url')}\n"
        contexto_str += f"Conteúdo: {res.get('trecho')}\n"

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Você é um analista investigativo experiente. Seu objetivo é consolidar dados brutos "
                   "em um dossiê executivo focado no objetivo fornecido. "
                   "As seções obrigatórias são: Visão Geral, Notícias Recentes, Situação Financeira, Reputação/Funcionários, Red Flags. "
                   "TODA afirmação contida no conteúdo de uma seção deve ser respaldada por fontes exatas extraídas do contexto. "
                   "Use estritamente os resultados brutos fornecidos abaixo.\n\n"
                   "Resultados Brutos:\n{contexto}"),
        ("user", "Empresa: {empresa}\nObjetivo: {objetivo}")
    ])
    
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "sua_chave_aqui":
        return {"dossie_rascunho": [{"titulo": "Mock", "conteudo": "Simulacao", "fontes": [], "confianca": "baixa"}]}

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    llm_estruturado = llm.with_structured_output(DossieRascunhoOutput)
    
    chain = prompt | llm_estruturado
    
    resultado = chain.invoke({
        "empresa": empresa, 
        "objetivo": objetivo,
        "contexto": contexto_str
    })
    
    secoes_dict = [secao.model_dump() for secao in resultado.secoes]
    
    return {"dossie_rascunho": secoes_dict}
