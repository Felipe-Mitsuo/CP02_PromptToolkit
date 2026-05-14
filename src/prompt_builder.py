def montar_prompt(instrucao, contexto, entrada, formato):

    prompt = f"""
INSTRUÇÃO:
{instrucao}

CONTEXTO:
{contexto}

ENTRADA:
{entrada}

FORMATO DE SAÍDA:
{formato}
"""

    return prompt


def adicionar_exemplos(prompt, exemplos):

    texto = "\nEXEMPLOS:\n"

    for exemplo in exemplos:

        texto += f"""
Entrada: {exemplo["entrada"]}
Saída: {exemplo["saida"]}
"""

    return texto + prompt


def adicionar_cot(prompt, passos):

    texto = "\nPENSE PASSO A PASSO:\n"

    for i, passo in enumerate(passos, start=1):

        texto += f"{i}. {passo}\n"

    return texto + prompt