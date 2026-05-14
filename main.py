import json
import os

from src.techniques import (
    zero_shot,
    few_shot,
    chain_of_thought,
    role_prompting
)

from src.llm_client import LLMClient
from src.evaluator import avaliar
from src.report import (
    gerar_tabela,
    gerar_graficos
)


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

arquivo = os.path.join(
    BASE_DIR,
    "data",
    "inputs.json"
)

with open(
    arquivo,
    "r",
    encoding="utf-8"
) as f:

    dados = json.load(f)


client = LLMClient()

resultados = []

for tarefa in dados["tarefas"]:

    for item in tarefa["dados"]:

        entrada = item["entrada"]
        esperado = item["esperado"]

        tecnicas = {
            "zero_shot":
            zero_shot(tarefa, entrada),

            "few_shot":
            few_shot(tarefa, entrada),

            "cot":
            chain_of_thought(
                tarefa,
                entrada
            )
        }

        for nome, prompt in tecnicas.items():

            resposta = client.chat(prompt)

            resultados.append({
                "tarefa": tarefa["nome"],
                "tecnica": nome,
                "entrada": entrada,
                "resposta":
                resposta["resposta"],
                "esperado": esperado,
                "acuracia":
                avaliar(
                    resposta["resposta"],
                    esperado
                ),
                "tempo_ms":
                resposta["tempo_ms"],
                "tokens":
                resposta["tokens"]
            })

        system, user = role_prompting(
            tarefa,
            entrada
        )

        resposta = client.chat(
            user,
            system=system
        )

        resultados.append({
            "tarefa": tarefa["nome"],
            "tecnica": "role_prompting",
            "entrada": entrada,
            "resposta":
            resposta["resposta"],
            "esperado": esperado,
            "acuracia":
            avaliar(
                resposta["resposta"],
                esperado
            ),
            "tempo_ms":
            resposta["tempo_ms"],
            "tokens":
            resposta["tokens"]
        })


df = gerar_tabela(resultados)

gerar_graficos(df)

print(df)