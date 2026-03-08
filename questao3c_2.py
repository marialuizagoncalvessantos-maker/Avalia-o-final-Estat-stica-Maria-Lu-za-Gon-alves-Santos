import pandas as pd
from google.colab import files
from scipy import stats

# Upload manual do arquivo CSV
uploaded = files.upload()

# Ler o dataset
df = pd.read_csv("bodyfat.csv")

# Escolher a coluna contínua que segue distribuição normal
coluna = "BodyFat"

# Calcular média e desvio padrão da coluna
media = df[coluna].mean()
desvio = df[coluna].std()

print(f"Média da coluna {coluna}: {media:.2f}")
print(f"Desvio padrão da coluna {coluna}: {desvio:.2f}")

# Definir o valor limite x (exemplo: BodyFat > 20)
x = 20

# Calcular o z-score
z = (x - media) / desvio
print(f"Z-score para {coluna} = {x}: {z:.2f}")

# Calcular probabilidade usando a função cdf
prob_menor = stats.norm.cdf(z)   # probabilidade de ser menor que x
prob_maior = 1 - prob_menor      # probabilidade de ser maior que x

print(f"Probabilidade de {coluna} > {x}: {prob_maior:.4f} ({prob_maior*100:.2f}%)")