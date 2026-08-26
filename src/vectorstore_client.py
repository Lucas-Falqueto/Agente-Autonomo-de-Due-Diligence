import os
import chromadb
import uuid

base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
db_path = os.path.join(base_dir, "data", "vectorstore")

client = chromadb.PersistentClient(path=db_path)

def obter_colecao(nome_colecao="dossies"):
    return client.get_or_create_collection(name=nome_colecao)

def salvar_resultado(texto: str, metadados: dict):
    if not texto.strip():
        return None
    colecao = obter_colecao()
    doc_id = str(uuid.uuid4())
    colecao.add(
        documents=[texto],
        metadatas=[metadados],
        ids=[doc_id]
    )
    return doc_id

def buscar_trechos(query: str, n_results: int = 3) -> list:
    colecao = obter_colecao()
    if colecao.count() == 0:
        return []
    
    resultados = colecao.query(
        query_texts=[query],
        n_results=min(n_results, colecao.count())
    )
    
    if not resultados["documents"] or not resultados["documents"][0]:
        return []
        
    return resultados["documents"][0]
