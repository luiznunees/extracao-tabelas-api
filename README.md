# Extração e Verificação de Números de Celular em PDF

Esta é uma API desenvolvida em FastAPI que permite extrair números de celular de arquivos PDF e verificar quais deles possuem uma conta ativa no WhatsApp.

## Funcionalidades

- Extrai números de celular que seguem o padrão "Cel.:" de um arquivo PDF.
- Formata os números para o padrão internacional (ex: 5511999999999).
- Verifica a existência de contas no WhatsApp para os números extraídos utilizando a API da Evolution.
- Retorna duas listas: uma com os números validados e outra com os inválidos.

## Como usar

### Pré-requisitos

- Python 3.6+
- pip

### Instalação

1. Clone este repositório:
   ```bash
   git clone <url-do-repositorio>
   cd <nome-do-repositorio>
   ```

2. Crie e ative um ambiente virtual (recomendado):
   ```bash
   python -m venv venv
   # No Windows
   venv\Scripts\activate
   # No macOS/Linux
   source venv/bin/activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

### Executando a API

Para iniciar o servidor da API, execute o seguinte comando no terminal:

```bash
uvicorn api:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

## Endpoint

### `POST /extract-and-verify/`

Este endpoint processa o arquivo PDF enviado, extrai os números de celular e os verifica no WhatsApp.

**Parâmetros (multipart/form-data):**

- `file`: O arquivo PDF a ser processado.
- `nome_instancia`: O nome da instância da API da Evolution a ser utilizada para a verificação.

**Exemplo de Requisição (usando cURL):**

```bash
curl -X POST "http://127.0.0.1:8000/extract-and-verify/" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@/caminho/para/seu/arquivo.pdf" \
     -F "nome_instancia=minha_instancia"
```

**Exemplo de Resposta (Sucesso):**

```json
{
  "validados": [
    "5511999999999",
    "5521988888888"
  ],
  "invalidos": [
    "5531977777777"
  ]
}
```

**Exemplo de Resposta (Nenhum número encontrado):**

```json
{
  "validados": [],
  "invalidos": [],
  "mensagem": "Nenhum número de celular encontrado no documento."
}
```

## Observações

- A chave da API (`apikey`) para a Evolution API está atualmente hardcoded no arquivo `core.py`. Para produção, é altamente recomendável que esta chave seja gerenciada de forma segura, por exemplo, através de variáveis de ambiente.
