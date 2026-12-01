from pathlib import Path
import pandas as pd

# Abre o arquivo automaticamente na mesma pasta do script
arquivo = Path(__file__).resolve().parent / "pessoas.csv"

if not arquivo.is_file():
    raise SystemExit(f"Arquivo CSV não encontrado: {arquivo}")

df = pd.read_csv(arquivo)

# Formata a renda para aparecer como R$ 15.594,52 nas duas tabelas
def formatar_reais(valor):
    numero = f"{valor:,.2f}".translate(str.maketrans(",.", ".,"))
    return f"R$ {numero}"

formato = {"renda": formatar_reais}

# Resultado 1: pessoas que atendem a pelo menos um critério
idade_40 = df["idade"] > 40
renda_5000 = df["renda"] > 5000
renda_15000 = df["renda"] > 15000

colunas = ["nome", "idade", "renda"]
tabela = df[colunas].copy()

respostas = {True: "Sim", False: "Não"}
tabela["Idade > 40"] = idade_40.map(respostas)
tabela["Renda > 5 mil"] = renda_5000.map(respostas)
tabela["Renda > 15 mil"] = renda_15000.map(respostas)

resultado_1 = tabela[idade_40 | renda_5000 | renda_15000]

print("\nRESULTADO 1 - Pessoas que atendem a pelo menos um critério")
print(resultado_1.to_string(index=False, formatters=formato))
print(f"Total: {len(resultado_1)} pessoas")

# Resultado 2: pessoas que passam pelos três filtros em sequência
mais_de_40 = df[df["idade"] > 40]
renda_acima_de_5000 = mais_de_40[mais_de_40["renda"] > 5000]
renda_acima_de_15000 = renda_acima_de_5000[renda_acima_de_5000["renda"] > 15000]

print("\nRESULTADO 2 - Pessoas que passam pelos três filtros")
print(renda_acima_de_15000[colunas].to_string(index=False, formatters=formato))
print(f"Total: {len(renda_acima_de_15000)} pessoas")