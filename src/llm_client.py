import os
import time

from dotenv import load_dotenv
from ollama import Client

load_dotenv()


class LLMClient:

    def __init__(self):

        api_key = os.getenv("OLLAMA_API_KEY")

        print("API KEY:", api_key)

        self.client = Client(
            host="https://ollama.com",
            headers={
                "Authorization":
                f"Bearer {api_key}"
            }
        )

        self.model = "gpt-oss:120b"

    def chat(self, prompt, system=""):

        inicio = time.time()

        resposta = self.client.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        fim = time.time()

        texto = resposta["message"]["content"]

        return {
            "resposta": texto,
            "tempo_ms": round((fim - inicio) * 1000, 2),
            "tokens": len(prompt.split())
        }