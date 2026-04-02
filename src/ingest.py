import os
from pathlib import Path
from dotenv import load_dotenv


from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()

for k in ("PGVECTOR_URL", "PGVECTOR_COLLECTION"):
    if k not in os.environ:
        raise ValueError(f"Missing enviroment variable: {k}")


script_dir = Path(__file__).parent
doc_path = script_dir.parent / "document.pdf"
loader = PyPDFLoader(str(doc_path))
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, 
    chunk_overlap=150,
    add_start_index=False
    ).split_documents(docs)

if not splitter:
    raise ValueError(f"No documents to process after splitting")

enriched = [
    Document(
        page_content=d.page_content,
        metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
    ) for d in splitter
]

ids = [f"doc-{i}" for i in range(len(enriched))]

embedding_model = OpenAIEmbeddings(
    model=os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    check_embedding_ctx_length=False
)

try:
    store = PGVector(
        embeddings=embedding_model,
        collection_name=os.getenv("PGVECTOR_COLLECTION"),
        connection=os.getenv("PGVECTOR_URL"),
        use_jsonb=True
    )

    store.add_documents(enriched,ids=ids)
except Exception as e:
    print("Erro ao conectar com o banco de dados ou processar documentos")
    print("Verifique a conexão com o Postgres e variáveis de ambiente")
    print(f"Detalhe: {e}")
    raise