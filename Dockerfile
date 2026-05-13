# Usar uma imagem oficial e leve do Python
FROM python:3.11-slim

# Definir o diretório de trabalho dentro do container
WORKDIR /app

# Copiar apenas o arquivo de dependências primeiro
# Isso aproveita o cache do Docker, acelerando builds futuros caso o código mude, mas os pacotes não
COPY requirements.txt .

# Instalar as dependências do Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo o restante do código do projeto para o container
COPY . .

# Garantir que as pastas de armazenamento e logs existam
RUN mkdir -p docs logs chroma_db

# Expor a porta que a API vai utilizar
EXPOSE 8000

# Comando para iniciar o servidor FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]