from scipy.stats import shapiro

# Selecionar todas as colunas numéricas do dataset
colunas_numericas = df.select_dtypes(include=["float64","int64"]).columns

# Testar cada coluna com Shapiro-Wilk
for coluna in colunas_numericas:
    estatistica, p_valor = shapiro(df[coluna])

    if p_valor > 0.05:
        resultado = "É normal (p > 0.05)"
    else:
        resultado = "Não é normal (p < 0.05)"

    print(f"{coluna}: Estatística={estatistica:.4f}, p-valor={p_valor:.6f} → {resultado}")