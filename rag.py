from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

CAMINHO_DB = "db"

prompt_template = """
Você é um assistente de perguntas e respostas.

Responda SOMENTE utilizando a base de conhecimento fornecida. Utilize exemplos da base de conhecimento para fundamentar suas respostas.

Pergunta:
{pergunta}

Base de conhecimento:
{base_conhecimento}

"""

def perguntar():

    pergunta = input("Escreva sua pergunta: ")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = Chroma(
        persist_directory=CAMINHO_DB,
        embedding_function=embeddings
    )

    resultados = db.similarity_search(
        pergunta,
        k=5
    )

    if len(resultados) == 0:
        print("Nenhum resultado encontrado")
        return

    base_conhecimento = "\n\n----\n\n".join(
        [doc.page_content for doc in resultados]
    )

    prompt = ChatPromptTemplate.from_template(
        prompt_template
    )

    mensagem = prompt.invoke({
        "pergunta": pergunta,
        "base_conhecimento": base_conhecimento
    })

    modelo = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    resposta = modelo.invoke(mensagem)

    print("\nResposta da IA:\n")
    print(resposta.content)

perguntar()