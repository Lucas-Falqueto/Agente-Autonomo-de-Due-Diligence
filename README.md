# 🕵️‍♂️ Agente Autônomo de Due Diligence

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20AI-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Interface-red)

Um agente inteligente impulsionado por LLMs (GPT-4o-mini) desenhado para investigar empresas e automatizar o processo de *Due Diligence*. O sistema orquestra múltiplas etapas de pesquisa profunda na web, indexação de evidências, auditoria anti-alucinação e síntese de informações, entregando um dossiê executivo pronto e exportável para PDF.

---

## 📑 Sumário

1. [Recursos Principais](#-recursos-principais)
2. [Arquitetura do Agente](#-arquitetura-do-agente)
3. [Pré-requisitos](#-pré-requisitos)
4. [Instalação e Configuração](#-instalação-e-configuração)
5. [Como Executar](#-como-executar)
6. [Estrutura do Projeto](#-estrutura-do-projeto)

---

## ✨ Recursos Principais

- **Pesquisa Autônoma:** Usa o *Tavily* para buscar de forma estruturada fontes recentes na internet sobre o alvo.
- **RAG Local e Indexação:** Utiliza o *ChromaDB* para indexação vetorial das evidências brutas, possibilitando consultas rápidas e contextualizadas pelo LLM.
- **Auditoria Anti-Alucinação (Nó Crítico):** O agente conta com uma sub-persona crítica que avalia o próprio trabalho antes de aprovar. Se o dossiê possuir furos lógicos, contradições ou ausência de fontes citadas, o agente entra em loop e refaz a pesquisa automaticamente.
- **Memória Cíclica e Persistência:** Gravação em disco via `AsyncSqliteSaver`, permitindo que os passos do agente fiquem rastreáveis e registrados sem perdas.
- **Exportação Nativa para PDF:** Dossiês formatados no modelo executivo são transformados de Markdown para PDF com design elegante usando bibliotecas Python puras.
- **Interface Gráfica (UI):** Desenvolvido em Streamlit com design moderno (*glassmorphism*), exibindo os *logs de raciocínio* do agente na tela central de comando em tempo real.

---

## 🧠 Arquitetura do Agente

O projeto é baseado em um modelo topológico cíclico (**StateGraph** via LangGraph). O fluxo consiste em 5 nós principais atuando em orquestração:

1. **Planejador:** Recebe o objetivo humano e traça as queries de busca estratégicas.
2. **Pesquisador:** Dispara as consultas na Web paralelamente via `asyncio`, faz o scraping e as armazena no ChromaDB.
3. **Sintetizador:** Cruza os achados do banco de dados para formar a primeira versão estruturada do dossiê.
4. **Crítico (Auditor):** Analisa friamente o rascunho. Reprova se não possuir referências claras ou se houver contradição frontal com os dados indexados. Se reprovado, despacha de volta ao Pesquisador. Se aprovado (ou ao atingir limite de tentativas), avança ao Finalizador.
5. **Finalizador:** Consolida as informações do dossiê em Markdown, injeta regras CSS e cria o documento final de entrega.

---

## ⚙️ Pré-requisitos

Para rodar este projeto em seu ambiente de desenvolvimento local, você precisará de:

- **Python 3.10** (ou versão superior).
- Chaves de API ativas de dois provedores:
  - [OpenAI](https://platform.openai.com) (Motor principal do modelo GPT-4o-mini).
  - [Tavily](https://tavily.com/) (Motor de Busca Otimizada para Agentes de IA).

---

## 🚀 Instalação e Configuração

Execute os passos abaixo em seu terminal para colocar o agente online:

1. **Clone o repositório e acesse a pasta raiz:**
   ```bash
   git clone https://github.com/Lucas-Falqueto/Agente-Autonomo-de-Due-Diligence.git
   cd due-diligence-agent
   ```

2. **Crie um ambiente virtual (venv):**
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual recém-criado:**
   - **No Windows:**
     ```powershell
     .\venv\Scripts\activate
     ```
   - **No Linux/Mac:**
     ```bash
     source venv/bin/activate
     ```

4. **Instale as dependências da aplicação:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure suas Variáveis de Ambiente:**
   - O projeto requer o arquivo `.env` para carregar as chaves de forma segura.
   - Renomeie o arquivo de exemplo `.env.example` para `.env` (ou crie um novo).
   - Insira suas credenciais dentro do arquivo:
     ```env
     OPENAI_API_KEY=sk-sua_chave_aqui
     TAVILY_API_KEY=tvly-sua_chave_aqui
     ```
     *(Nota de segurança: Se o sistema rodar sem as chaves da OpenAI válidas, ele automaticamente engatará num "Modo Mock" seguro para simular e testar o funcionamento topológico sem gerar erros).*

---

## 💻 Como Executar

Com o ambiente virtual ativado e as variáveis mapeadas, dispare o frontend Streamlit:

```bash
streamlit run app.py
```

O seu navegador padrão abrirá automaticamente na aba de operação (`http://localhost:8501`). O uso é intuitivo:
1. Digite a **Empresa Alvo** no menu lateral esquerdo.
2. Defina qual é o seu **Objetivo Principal** com a due diligence.
3. Clique no botão de **Iniciar Investigação**.
4. Observe a "Central de Comando" enquanto o agente estrutura, falha, corrige e aprende em tempo real!

---

## 📁 Estrutura do Projeto

```text
due-diligence-agent/
├── app.py                     # Interface Gráfica principal (UI Streamlit)
├── requirements.txt           # Definição e fixação das dependências
├── .env                       # (Ignorado no Git) Variáveis locais de chaves API
├── src/
│   ├── state.py               # Definição de Tipagens robustas e Dicionário de Estado global
│   ├── vectorstore_client.py  # Conexão Local e buscas semânticas (RAG) no ChromaDB
│   ├── graph/
│   │   └── workflow.py        # Orquestração do StateGraph e edge-routing condicional
│   ├── nodes/                 # Atores autônomos (Planejador, Pesquisador, Sintetizador, Crítico, Finalizador)
│   ├── tools/                 # Armas do agente (Integração Search Tavily, Extratores Web)
│   └── utils/
│       └── pdf.py             # Módulo conversor avançado de Markdown -> HTML -> PDF nativo
└── tests/                     # Scripts de Validação Unitária para cada estágio do grafo e do loop
```

---
