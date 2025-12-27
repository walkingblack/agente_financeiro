# Agente financeiro que responde a perguntas sobre finanças pessoais usando a API Groq.
import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
from agents.agente_financeiro import responder_pergunta

def main():
    pergunta = "Quais são as melhores práticas para economizar dinheiro? E como investir de forma segura?"
    resposta = responder_pergunta(pergunta)
    print("Pergunta:", pergunta)
    print("Resposta:", resposta)

if __name__ == "__main__":
    main()
