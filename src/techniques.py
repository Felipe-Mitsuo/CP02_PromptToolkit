import json
import os

from src.prompt_builder import (
    montar_prompt,
    adicionar_exemplos,
    adicionar_cot
)


def zero_shot(tarefa, entrada):

    return montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )


def few_shot(tarefa, entrada):

    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )

    return adicionar_exemplos(
        prompt,
        tarefa["exemplos_fewshot"]
    )


def chain_of_thought(tarefa, entrada):

    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )

    return adicionar_cot(
        prompt,
        tarefa["passos_cot"]
    )


def role_prompting(tarefa, entrada):

    BASE_DIR = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    arquivo = os.path.join(
        BASE_DIR,
        "prompts",
        "system_prompts.json"
    )

    with open(
        arquivo,
        "r",
        encoding="utf-8"
    ) as f:

        personas = json.load(f)

    system = personas[tarefa["persona"]]

    user = montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )

    return system, user