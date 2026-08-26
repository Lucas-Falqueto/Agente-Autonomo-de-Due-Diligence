import streamlit as st
import asyncio
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from graph.workflow import workflow
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from dotenv import load_dotenv
from utils.pdf import markdown_to_pdf

load_dotenv()

st.set_page_config(page_title="Agente Due Diligence", page_icon="🕵️‍♂️", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .hero-title {
        background: linear-gradient(45deg, #2193b0 0%, #6dd5ed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3.5rem;
        padding-bottom: 0;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    
    .hero-subtitle {
        color: #7f8c8d;
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 3rem;
        font-weight: 400;
    }
    
    /* Customização Global de Botões */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #2193b0 0%, #6dd5ed 100%);
        color: white;
        border-radius: 8px;
        border: none;
        box-shadow: 0 4px 15px rgba(33, 147, 176, 0.3);
        transition: all 0.3s ease;
        font-weight: 600;
    }
    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(33, 147, 176, 0.4);
        color: white;
        border: none;
    }

    /* Container do Dossiê para destacar do fundo */
    .dossier-box {
        background-color: rgba(128, 128, 128, 0.05); 
        border-radius: 12px;
        padding: 2.5rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        margin-top: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Responsividade */
    @media (max-width: 768px) {
        .hero-title { font-size: 2.5rem; }
    }
    
    .stHeadingContainer a, h1 a, h2 a, h3 a, h4 a, h5 a, h6 a {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="hero-title">Agente Autônomo de Due Diligence</h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-subtitle">Inteligência Artificial investigando empresas e auditando evidências para você em tempo real.</p>', unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Parâmetros da Missão")
    st.markdown("Preencha os dados abaixo para despachar o agente.")
    
    empresa = st.text_input("🏢 Empresa Alvo", placeholder="Ex: OpenAI", help="Nome da organização a ser investigada.")
    objetivo = st.text_input("🎯 Objetivo Principal", placeholder="Ex: Riscos de investimento", help="O foco que o analista deve ter no dossiê.")
    
    st.markdown("---")
    iniciar = st.button("🚀 Iniciar Investigação", use_container_width=True)
    
    st.markdown("---")
    st.markdown("### 📊 Tecnologias do Projeto")
    st.markdown("- **LangGraph** (Orquestração Cíclica)\n- **Tavily** (Busca Web em Tempo Real)\n- **ChromaDB** (Indexação Vetorial)\n- **GPT-4o-mini** (LLM Sintetizador e Crítico)")

if iniciar:
    if not empresa or not objetivo:
        st.warning("⚠️ Por favor, preencha a empresa e o objetivo na barra lateral.")
    else:
        if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "sua_chave_aqui":
            st.warning("⚠️ OPENAI_API_KEY não encontrada. O agente rodará em modo simulado (mock).")
            
        estado_inicial = {
            "empresa": empresa,
            "objetivo": objetivo,
            "iteracao": 0,
            "max_iteracoes": 3,
            "resultados_brutos": [],
            "dossie_rascunho": [],
            "criticas": [],
            "plano_busca": [],
            "aprovado": False,
            "dossie_final": ""
        }
        
        config = {"configurable": {"thread_id": "streamlit-session-premium"}}

        async def run_agent():
            async with AsyncSqliteSaver.from_conn_string("checkpoints.sqlite") as memory:
                app = workflow.compile(checkpointer=memory)
                
                st.markdown("### 📡 Central de Comando")
                with st.status("🧠 **Agente operando...** Acompanhe o raciocínio abaixo:", expanded=True) as status:
                    async for output in app.astream(estado_inicial, config=config):
                        for node_name, state in output.items():
                            
                            if node_name == "planejador":
                                st.markdown("📝 **Planejador:** Estruturando plano de investigação estratégica...")
                                
                            elif node_name == "pesquisador":
                                st.markdown("🔍 **Pesquisador:** Varrendo a web e indexando evidências no Vectorstore...")
                                
                            elif node_name == "sintetizador":
                                st.markdown("✍️ **Sintetizador:** Cruzando fontes e redigindo rascunho do dossiê...")
                                
                            elif node_name == "critico":
                                st.markdown("⚖️ **Crítico:** Analisando minuciosamente o rascunho contra as evidências (Anti-Alucinação)...")
                                if state.get("aprovado"):
                                    st.success("✅ **Auditoria:** Dossiê APROVADO! O texto reflete os dados fidedignamente.")
                                else:
                                    criticas_texto = "\n- ".join(state.get("criticas", []))
                                    st.error(f"❌ **Auditoria:** Falhas ou falta de fontes detectadas. Exigindo nova pesquisa...\n\n**Pontos a corrigir:**\n- {criticas_texto}")
                                    
                            elif node_name == "finalizador":
                                st.markdown("📑 **Finalizador:** Aplicando formatação executiva e consolidando rodapé de fontes...")
                                status.update(label="✅ Operação Concluída com Sucesso!", state="complete", expanded=False)
                                return state.get("dossie_final")
                                
            return None

        dossie_result = None
        try:
            dossie_result = asyncio.run(run_agent())
        except Exception as e:
            st.error(f"Ocorreu um erro catastrófico na execução: {e}")
            
        if dossie_result:
            st.markdown("---")
            col1, col2 = st.columns([0.7, 0.3])
            
            with col1:
                st.markdown("### 🏆 Dossiê Oficial Finalizado")
                
            with col2:
                try:
                    pdf_bytes = markdown_to_pdf(dossie_result)
                    st.download_button(
                        label="📄 Download PDF Executivo",
                        data=pdf_bytes,
                        file_name=f"Dossie_Due_Diligence_{empresa.replace(' ', '_')}.pdf",
                        mime="application/pdf",
                        type="primary",
                        use_container_width=True
                    )
                except Exception as e:
                    st.warning(f"Erro ao gerar PDF: {e}")

            st.markdown('<div class="dossier-box">', unsafe_allow_html=True)
            st.markdown(dossie_result)
            st.markdown('</div>', unsafe_allow_html=True)
