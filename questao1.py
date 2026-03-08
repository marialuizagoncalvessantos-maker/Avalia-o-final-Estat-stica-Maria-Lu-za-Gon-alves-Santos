import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import shapiro
from google.colab import files

# Upload manual do arquivo CSV
uploaded = files.upload()

# Ler o dataset
df = pd.read_csv("bodyfat.csv")

def questao1(opcao):
    if opcao == "a":
        # Questão 1a - Métricas de posição e dispersão
        print("\n--- Questão 1a ---")
        print(df[["Age","Weight","BodyFat"]].describe())

        print("\nModa:")
        print("Age:", df["Age"].mode()[0])
        print("Weight:", df["Weight"].mode()[0])
        print("BodyFat:", df["BodyFat"].mode()[0])

    elif opcao == "b":
        # Questão 1b - Correlação
        print("\n--- Questão 1b ---")
        print("Correlação Weight vs Abdomen:")
        print(df[["Weight","Abdomen"]].corr())

        print("\nCorrelação Height vs Neck:")
        print(df[["Height","Neck"]].corr())

    elif opcao == "c":
        # Questão 1c - Normalidade
        print("\n--- Questão 1c ---")
        cols_continuas = ["Weight", "Height", "Neck", "Abdomen", "BodyFat", "Age"]
        for col in cols_continuas:
            stat, p = shapiro(df[col])
            print(f"{col}: Estatística={stat:.4f}, p-valor={p:.4f}")
            if p > 0.05:
                print(f"→ {col} A coluna escolhida apresentou p-valor acima de 0.05 e, junto com o boxplot que mostrou simetria e poucos valores extremos, concluí que ela segue uma distribuição normal.\n")
                sns.boxplot(df[col])
                plt.title(f"Boxplot da coluna {col}")
                plt.show()
                break
        else:
            print("Nenhuma coluna testada segue distribuição normal (p < 0.05).")

    else:
        print("Opção inválida. Escolha 'a', 'b', 'c' ou 's'.")

# ---------------- MENU EM LOOP ----------------
while True:
    print("\nQuestão 1 - Escolha a opção:")
    print("a) Métricas de posição e dispersão")
    print("b) Correlação entre colunas")
    print("c) Teste de normalidade + boxplot")
    print("s) Sair")

    opcao = input("Digite a opção desejada (a, b, c ou s): ").lower()

    if opcao == "s":
        print("Menu encerrado!")
        break
    else:
        questao1(opcao)