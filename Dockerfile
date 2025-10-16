# Usar uma imagem base oficial do Python.
# python:3.9-slim é uma boa escolha por ser leve.
FROM python:3.9-slim

# Definir o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copiar o arquivo de dependências primeiro para aproveitar o cache do Docker
COPY requirements.txt .

# Instalar as dependências
# --no-cache-dir garante que não haverá cache do pip, mantendo a imagem menor
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo o código da aplicação para o diretório de trabalho
COPY . .

# Expor a porta em que a API será executada
EXPOSE 8000

# O comando para iniciar a aplicação quando o contêiner for executado
# Usamos uvicorn para rodar a aplicação FastAPI
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
