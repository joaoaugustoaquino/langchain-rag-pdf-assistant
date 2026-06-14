# LangChain RAG PDF Assistant
Sistema de perguntas e respostas utilizando arquitetura RAG (Retrieval-Augmented Generation)
com LangChain, ChromaDB, HuggingFace Embeddings e Google Gemini.
## Sobre o projeto
Este projeto implementa um pipeline completo de RAG:
PDF
|
v
Extração de texto
|
v
Divisão em chunks
|
v
Embeddings
|
v
Banco vetorial ChromaDB
|
v
Busca semântica
|
v
Gemini
|
v
Resposta da IA
O sistema permite colocar qualquer arquivo PDF dentro da pasta base/ e utilizar
esse conteúdo como conhecimento para perguntas.
## Estrutura do projeto
langchain-rag-pdf-assistant/
base/
- PDFs utilizados como conhecimento
db/
- banco vetorial criado automaticamente
criar_db.py
- responsável por criar a base vetorial
rag.py
- responsável pela busca e geração de respostas
main.py
- ponto de entrada da aplicação
requirements.txt
- dependências do projeto
.env
- chave da API do Gemini
  
## Tecnologias
- Python
- LangChain
- ChromaDB
- HuggingFace Sentence Transformers
- Google Gemini API
- python-dotenv
  
## Como executar
### 1. Clonar o projeto
git clone [langchain-rag-pdf-assistant](https://github.com/joaoaugustoaquino/langchain-rag-pdf-assistant.git)
cd langchain-rag-pdf-assistant
### 2. Criar ambiente virtual
python -m venv .venv

Ativar no Windows:
.venv\\Scripts\\activate

Ativar Linux/macOS:
source .venv/bin/activate
### 3. Instalar dependencias
pip install -r requirements.txt
## Configurar chave da API Gemini
Acesse:
https://aistudio.google.com/app/apikey

Crie uma API Key e copie o valor.

Crie um arquivo chamado:
.env

Adicione:
GOOGLE_API_KEY=sua_chave_aqui

## Executar
python main.py

Na primeira execução o sistema:

1. Carrega os PDFs
2. Divide o conteúdo em chunks
3. Cria embeddings
4. Cria o banco ChromaDB

Depois disso será possível realizar perguntas.

## Funcionamento do RAG
Retrieval:

O sistema busca os trechos mais relacionados com a pergunta.

Generation:
O Gemini recebe a pergunta junto com os trechos encontrados
e gera a resposta baseada no conteúdo recuperado.

## Atualizar documentos
Ao adicionar novos PDFs:

1. Coloque os arquivos na pasta base/
2. Remova a pasta db/
3. Execute novamente:

python main.py

## Observações
- Nunca envie o arquivo .env para o GitHub.
- A pasta db é criada automaticamente.
- O banco vetorial não precisa ser versionado.
- A qualidade das respostas depende dos documentos utilizados.
