from dotenv import load_dotenv
import os

from criar_db import criar_db
from rag import perguntar

load_dotenv()


if not os.path.exists("db"):
    print("Banco não encontrado. Criando...")

    criar_db()


while True:
    pergunta = input("\nPergunta: ")

    if pergunta.lower() == "sair":
        break

    resposta = perguntar(pergunta)

    print("\nResposta:")
    print(resposta)