from state import AgentState

def no_finalizador(state: AgentState) -> dict:
    """Consolida o dossiê em formato Markdown com rodapé e confiança agregada."""
    rascunho = state.get("dossie_rascunho", [])
    
    todas_fontes = {}
    
    dossie_markdown = "# Dossiê de Due Diligence\n\n"
    dossie_markdown += f"**Empresa alvo:** {state.get('empresa')}\n"
    dossie_markdown += f"**Objetivo:** {state.get('objetivo')}\n\n"
    dossie_markdown += "---\n\n"
    
    for sec in rascunho:
        confianca = str(sec.get('confianca', 'baixa')).upper()
        dossie_markdown += f"## {sec.get('titulo')} (Confiança: {confianca})\n\n"
        dossie_markdown += f"{sec.get('conteudo')}\n\n"
        
        for fonte in sec.get("fontes", []):
            url = str(fonte.get("url", "")).strip()
            if url and url not in todas_fontes:
                todas_fontes[url] = len(todas_fontes) + 1
            
            if url:
                dossie_markdown += f"> *Fonte [{todas_fontes[url]}]: {fonte.get('trecho')}*\n\n"
                
    dossie_markdown += "---\n\n"
    dossie_markdown += "### Rodapé de Fontes\n"
    if todas_fontes:
        for url, indice in todas_fontes.items():
            dossie_markdown += f"[{indice}] {url}\n"
    else:
        dossie_markdown += "Nenhuma fonte confiável registrada.\n"
        
    return {"dossie_final": dossie_markdown}
