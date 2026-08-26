from typing import TypedDict, List, Literal

class Fonte(TypedDict):
    url: str
    trecho: str
    data_publicacao: str | None

class SecaoDossie(TypedDict):
    titulo: str
    conteudo: str
    fontes: List[Fonte]
    confianca: Literal["alta", "media", "baixa"]

class AgentState(TypedDict):
    empresa: str
    objetivo: str
    plano_busca: List[str]
    resultados_brutos: List[dict]
    dossie_rascunho: List[SecaoDossie]
    criticas: List[str]
    iteracao: int
    max_iteracoes: int
    aprovado: bool
    dossie_final: str
