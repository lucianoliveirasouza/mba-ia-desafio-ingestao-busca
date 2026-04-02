import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_postgres import PGVector
from langchain_core.messages import HumanMessage

PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""

def search_prompt(question=None):
    load_dotenv()

    for k in ("PGVECTOR_URL" , "PGVECTOR_COLLECTION","OPENAI_API_KEY","CHAT_MODEL"):
        if not os.getenv(k):
            raise ValueError(f"Missing enviroment variable: {k}")

    try:
        embeddings = OpenAIEmbeddings(
            model=os.getenv("OPENAI_MODEL", "text-embedding-3-small"),
            check_embedding_ctx_length=False
        )

        store = PGVector(
            embeddings=embeddings,
            collection_name=os.getenv("PGVECTOR_COLLECTION"),
            connection=os.getenv("PGVECTOR_URL"),
            use_jsonb=True
        )

        def _run(user_question: str) -> str:
            docs = store.similarity_search(user_question, k=10)
            contexto = "\n\n".join(d.page_content.strip() for d in docs if d.page_content)

            if not contexto:
                return "Não tenho informações necessárias para responder sua pergunta."
            
            prompt = PROMPT_TEMPLATE.format(contexto=contexto, pergunta=user_question)

            chat_model = os.getenv("CHAT_MODEL", "gpt-5-nano")

            client = ChatOpenAI(
                model=chat_model,
                api_key=os.getenv("OPENAI_API_KEY"),
                temperature=0.7
            )

            message = HumanMessage(content=prompt)
            response = client.invoke([message])

            if response and response.content:
                return response.content
            return "Não tenho informações necessárias para responder sua pergunta."
        
        if question is None:
            return _run
        
        return (_run(question))
    except Exception as exec:
        print(f"Erro ao executar busca e responder a pergunta: {exec}")
        raise



