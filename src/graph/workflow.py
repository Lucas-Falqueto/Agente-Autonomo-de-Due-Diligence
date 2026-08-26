from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.planejador import no_planejador
from nodes.pesquisador import no_pesquisador
from nodes.sintetizador import no_sintetizador
from nodes.critico import no_critico
from nodes.finalizador import no_finalizador

def roteador(state: AgentState) -> str:
    aprovado = state.get("aprovado", False)
    iteracao = state.get("iteracao", 0)
    max_iteracoes = state.get("max_iteracoes", 3)
    
    if aprovado or iteracao >= max_iteracoes:
        return "finalizador"
        
    return "pesquisador"

workflow = StateGraph(AgentState)

workflow.add_node("planejador", no_planejador)
workflow.add_node("pesquisador", no_pesquisador)
workflow.add_node("sintetizador", no_sintetizador)
workflow.add_node("critico", no_critico)
workflow.add_node("finalizador", no_finalizador)

workflow.set_entry_point("planejador")
workflow.add_edge("planejador", "pesquisador")
workflow.add_edge("pesquisador", "sintetizador")
workflow.add_edge("sintetizador", "critico")

workflow.add_conditional_edges(
    "critico",
    roteador,
    {
        "pesquisador": "pesquisador",
        "finalizador": "finalizador"
    }
)

workflow.add_edge("finalizador", END)

app = workflow.compile()
