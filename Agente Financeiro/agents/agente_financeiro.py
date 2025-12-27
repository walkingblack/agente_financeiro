# Agente financeiro que responde a perguntas sobre finanças pessoais usando a API Groq.
import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def responder_pergunta(pergunta: str) -> str:
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": pergunta,
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

if __name__ == "__main__":
    pergunta = "Quais são as melhores práticas para economizar dinheiro? E como investir de forma segura?"
    resposta = responder_pergunta(pergunta)
    print("Pergunta:", pergunta)
    print("Resposta:", resposta)

