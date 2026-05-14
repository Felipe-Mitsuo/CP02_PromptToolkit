TASKS = [

    {
        "nome": "classificacao_sentimento",
        "tipo": "classificacao",

        "instrucao": (
            "Classifique o sentimento como "
            "POSITIVO, NEGATIVO ou MISTO"
        ),

        "formato_output": (
            "Responda apenas com a classificação"
        ),

        "exemplos_fewshot": [
            {
                "input": "Produto excelente",
                "output": "POSITIVO"
            },
            {
                "input": "Veio quebrado",
                "output": "NEGATIVO"
            },
            {
                "input": "Bom mas caro",
                "output": "MISTO"
            }
        ],

        "passos_cot": [
            "Identifique pontos positivos",
            "Identifique pontos negativos",
            "Compare os dois",
            "Escolha a classificação final"
        ],

        "persona": "analista_cx"
    },


    {
        "nome": "extracao_dados",
        "tipo": "extracao",

        "instrucao": (
            "Extraia produto, preço e problema "
            "em formato JSON"
        ),

        "formato_output": (
            '{"produto":"","preco":"","problema":""}'
        ),

        "exemplos_fewshot": [
            {
                "input": "Notebook Dell de R$3500 com tela quebrada",
                "output": (
                    '{"produto":"Notebook Dell",'
                    '"preco":"R$3500",'
                    '"problema":"tela quebrada"}'
                )
            }
        ],

        "passos_cot": [
            "Identifique o produto",
            "Identifique o preço",
            "Identifique o problema",
            "Monte o JSON"
        ],

        "persona": "analista_tecnico"
    },


    {
        "nome": "resumo_reviews",
        "tipo": "sumarizacao",

        "instrucao": (
            "Resuma o review em no máximo 2 frases"
        ),

        "formato_output": (
            "Resumo curto e objetivo"
        ),

        "exemplos_fewshot": [
            {
                "input": "Entrega rápida e produto excelente",
                "output": (
                    "Cliente elogiou entrega rápida e qualidade do produto"
                )
            }
        ],

        "passos_cot": [
            "Identifique pontos principais",
            "Remova detalhes irrelevantes",
            "Crie resumo objetivo"
        ],

        "persona": "gerente_relatorios"
    }
]