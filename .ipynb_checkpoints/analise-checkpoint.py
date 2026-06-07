import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("faturamento.csv")

#total = df["valor"].sum()

#print(f"Total faturado: R$ {total:,.2f}")

#resumo = df.groupby("convenio")["valor"].sum()

#print(resumo)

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

plt.savefig("grafico.png")