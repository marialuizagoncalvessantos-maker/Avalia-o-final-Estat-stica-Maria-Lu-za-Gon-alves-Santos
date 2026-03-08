# 1. Importar bibliotecas
import pandas as pd
import numpy as np
from google.colab import files

# 2. Fazer upload manual do arquivo CSV
uploaded = files.upload()

# 3. Ler o arquivo CSV
df = pd.read_csv("bodyfat.csv")

# 4. Explorar o dataset
print("Primeiras linhas do dataset:")
print(df.head())

print("\nInformações gerais do dataset:")
print(df.info())

print("\nEstatísticas descritivas básicas:")
print(df.describe())

print("\nNomes das colunas:")
print(df.columns)