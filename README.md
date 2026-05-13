# 🧠 EVA Agent API

Um assistente digital corporativo (RAG - Retrieval-Augmented Generation) construído com arquitetura pronta para nuvem (Cloud-Native). O projeto implementa busca semântica em documentos locais, geração de respostas com avaliação contínua (alucinação/aderência) e observabilidade estruturada.

## 🏗 Arquitetura e Stack
* **API:** FastAPI (Assíncrono e de alta performance)
* **LLM & Orquestração:** LangChain
* **Vector DB & Embeddings:** ChromaDB + HuggingFace (`all-MiniLM-L6-v2`) rodando 100% localmente.
* **Mock/Adapter Layer:** Simulação de AWS Bedrock e AWS CloudWatch Logs.
* **Qualidade:** Pytest para testes e Docker para conteinerização.

## 🚀 Como Executar (Local)

1. **Clone o repositório e crie o ambiente:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

```

2. **Adicione documentos:** Coloque seus arquivos `.md` na pasta `docs/`.
3. **Inicie o servidor:**
```bash
uvicorn app.main:app --reload

```



## 🐳 Como Executar (Docker)

```bash
docker build -t eva-agent-api .
docker run -p 8000:8000 --name eva-container eva-agent-api

```

## 🎯 Endpoints Principais

Acesse o Swagger UI em `http://127.0.0.1:8000/docs` para interagir com a API.

* `GET /health`: Health check da aplicação.
* `POST /documents/index`: Processa (chunking/embedding) os documentos e salva no ChromaDB.
* `POST /assistant/ask`: Recebe uma pergunta e retorna a resposta com métricas de avaliação.
* `GET /assistant/logs`: Visualiza os logs estruturados em JSON.

```

