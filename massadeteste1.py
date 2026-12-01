import pandas as pd

dados = {
    "Nome": ["Ana", "Bruno", "Carla", "Diego", "Eva", "Felipe", "Giovana"],
    "Idade": [22, 30, 25, 28, 24, 35, 27],
    "Cidade": [
        "Recife", "Recife", "Recife",
        "Salvador", "Salvador",
        "São Paulo", "Manaus"
    ]
}

pessoas = pd.DataFrame(dados)

filtro = pessoas["Cidade"] == "Recife"
moradores_recife = pessoas[filtro]

print(moradores_recife)