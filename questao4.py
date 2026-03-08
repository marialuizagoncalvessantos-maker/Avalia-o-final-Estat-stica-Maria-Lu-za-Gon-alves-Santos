import pandas as pd
from google.colab import files
from scipy import stats

# Upload manual do arquivo CSV
uploaded = files.upload()

# Ler o dataset
df = pd.read_csv("bodyfat.csv")

# Escolher coluna A (contínua) e coluna B (para filtragem)
coluna_A = "BodyFat"
coluna_B = "Abdomen"

# Média geral da coluna A
media_geral = df[coluna_A].mean()
print(f"Média geral de {coluna_A}: {media_geral:.2f}")

# Filtrar registros onde coluna B >= 85
df_filtrado = df[df[coluna_B] >= 85]

# Média da coluna A após filtragem
media_filtrada = df_filtrado[coluna_A].mean()
print(f"Média de {coluna_A} após filtragem ({coluna_B} >= 85): {media_filtrada:.2f}")

# Teste t de Student para comparar as médias
estatistica, p_valor = stats.ttest_ind(df[coluna_A], df_filtrado[coluna_A])

print(f"Estatística do teste t: {estatistica:.4f}")
print(f"p-valor: {p_valor:.6f}")

# Interpretação do resultado com base em 95% de confiança
if p_valor < 0.05:
    print("→ Com 95% de confiança, podemos afirmar que as médias são significativamente diferentes.")
else:
    print("→ Com 95% de confiança, NÃO podemos afirmar que as médias são diferentes.")