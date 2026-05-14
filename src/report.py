import pandas as pd
import matplotlib.pyplot as plt


def gerar_tabela(resultados):

    df = pd.DataFrame(resultados)

    df.to_csv(
        "output/resultados.csv",
        index=False
    )

    return df


def gerar_graficos(df):

    media_tempo = df.groupby(
        "tecnica"
    )["tempo_ms"].mean()

    media_tempo.plot(kind="bar")

    plt.title("Tempo médio")

    plt.savefig(
        "output/graficos/tempo.png"
    )

    plt.close()