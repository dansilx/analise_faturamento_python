import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("faturamento.csv")

#total = df["valor"].sum()

#print(f"Total faturado: R$ {total:,.2f}")

#resumo = df.groupby("convenio")["valor"].sum()

#print(resumo)
"""
resumo = (
    df.groupby("convenio")["valor"]
    .sum()
    .sort_values(ascending=False)
)

resumo.plot(kind="bar")

plt.title("Faturamento por Convênio")
plt.ylabel("Valor")
plt.tight_layout()

#print(resumo)
plt.show()
#plt.savefig("grafico.png")

resumo.to_excel("resultado.xlsx")
"""

mensal = (
    df.groupby("competencia")["valor"]
    .sum()
)

#print(mensal)

mensal.plot(kind="line", marker="o")

plt.title("Evolução do Faturamento")
plt.ylabel("Valor")
plt.savefig("evolucao_faturamento.png")