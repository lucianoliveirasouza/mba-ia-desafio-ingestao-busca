# Desafio MBA Engenharia de Software com IA - Full Cycle

Sistema de ingestão de documentos PDF e busca inteligente com respostas geradas por IA utilizando embeddings OpenAI e PGVector.

## 📋 Pré-requisitos

- Python 3.8+
- PostgreSQL com extensão `pgvector`
- OpenAI API Key (para embeddings e chat)
- Git

## 🚀 Instalação e Configuração

### 1. Clonar o repositório

```bash
git clone https://github.com/lucianoliveirasouza/mba-ia-desafio-ingestao-busca.git
cd mba-ia-desafio-ingestao-busca-main
```

### 2. Criar e ativar ambiente virtual

#### Windows (PowerShell/CMD):
```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
# PostgreSQL/PGVector
PGVECTOR_URL=postgresql://usuario:senha@localhost:5432/nome_db
PGVECTOR_COLLECTION=nome_colecao

# OpenAI
OPENAI_API_KEY=sk-xxxxxxxxxxxxx
OPENAI_MODEL=text-embedding-3-small
CHAT_MODEL=gpt-4o-mini

```

### 5. Preparar o documento PDF

Coloque o arquivo `document.pdf` na raiz do projeto (mesmo nível do `README.md`).

## 📚 Executar Ingestão do Documento

A ingestão carrega o PDF, divide em chunks, gera embeddings e armazena no PGVector.

```bash
cd src
python ingest.py
```

**Saída esperada:**
```
Documentos processados com sucesso.
```

## 💬 Executar Chat/Prompts

### Modo 1: Pergunta via linha de comando

```bash
python chat.py "Qual é o ano de fundação da empresa X?"
```

### Modo 2: Chat interativo

```bash
python chat.py
```

Após iniciar, você verá:
```
Chat iniciado. Digite sua pergunta (ou 'sair' para encerrar).
> Sua pergunta aqui
```

Digite `sair`, `exit` ou `quit` para encerrar.

## 🔍 Exemplo de Uso Completo

```bash
# 1. Ativar ambiente
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# 2. Fazer ingestão
cd src
python ingest.py

# 3. Fazer perguntas
python chat.py "Quantas empresas foram fundadas em 2021?"
python chat.py "Qual é o faturamento da empresa X?"

# 4. Chat interativo
python chat.py
> Liste todas as empresas
> Qual é a maior empresa por faturamento?
> sair
```

## 🏗️ Arquitetura

- **ingest.py**: Carrega PDF, divide em chunks com `RecursiveCharacterTextSplitter`, gera embeddings com OpenAI e armazena em PGVector
- **search.py**: Busca documentos similares no PGVector e gera respostas com ChatOpenAI
- **chat.py**: Interface CLI que utiliza `search_prompt()` para responder perguntas

## ⚙️ Configuração do Banco de Dados

### Instalar PostgreSQL + pgvector

#### Docker (recomendado):
```bash
docker-compose -f docker-compose.yml up -d


## 🐛 Troubleshooting

### Erro de embedding model
Se receber erro sobre `text-embedding-3-small`, certifique-se de:
- OpenAI API Key está válida e configurada
- Variável `check_embedding_ctx_length=False` está ativa

### Erro de conexão PostgreSQL
- Verifique se PostgreSQL está rodando
- Confirme credenciais em `PGVECTOR_URL`
- Teste com: `psql postgresql://usuario:senha@localhost:5432/nome_db`

### Erro de prompt/resposta vazia
- Certifique-se de que o documento foi ingerido com sucesso
- Verifique se as variáveis `PGVECTOR_COLLECTION` e `OPENAI_API_KEY` estão corretas

## 📝 Notas

- O sistema utiliza **apenas OpenAI ChatOpenAI**
- Embeddings são gerados com `text-embedding-3-small`
- Chat é realizado com `gpt-5-nano` por padrão
- Respostas são baseadas estritamente no documento ingerido