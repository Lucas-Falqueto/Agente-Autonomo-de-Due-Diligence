from typing import List
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from state import AgentState

class PlanoBusca(BaseModel):
    queries: List[str] = Field(description="Lista de 4 a 6 consultas de busca para o processo de due diligence.")

def no_planejador(state: AgentState) -> dict:
    """Nó responsável por gerar o plano de busca inicial."""
    import os
    empresa = state["empresa"]
    objetivo = state["objetivo"]
    
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "sua_chave_aqui":
        return {"plano_busca": [f"Visão Geral {empresa}", f"Finanças {empresa}"]}

    
    # Prompt do planejador
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Você é um analista de due diligence especializado em pesquisar empresas. "
                   "Crie um plano de busca contendo entre 4 e 6 queries direcionadas para investigar uma empresa. "
                   "As buscas devem cobrir visão geral, notícias recentes, situação financeira, reputação de funcionários e controvérsias/riscos."),
        ("user", "Empresa: {empresa}\nObjetivo: {objetivo}")
    ])
    
    # Configurando o LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    
    # Forçando saída estruturada
    llm_estruturado = llm.with_structured_output(PlanoBusca)
    
    # Chain de execução
    chain = prompt | llm_estruturado
    
    resultado = chain.invoke({"empresa": empresa, "objetivo": objetivo})
    
    return {"plano_busca": resultado.queries}
