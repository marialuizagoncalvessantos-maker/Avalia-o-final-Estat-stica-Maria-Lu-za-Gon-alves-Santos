import pandas as pd
from google.colab import files

# Upload manual do arquivo CSV
uploaded = files.upload()

# Ler o dataset
df = pd.read_csv("bodyfat.csv")

def questao2(opcao):
    total = len(df)  # tamanho do espaço amostral

    if opcao == "a":
        # Questão 2a - Probabilidade de Age > 40
        casos = len(df[df["Age"] > 40])
        prob = casos / total
        print("\n--- Questão 2a ---")
        print(f"Total de casos: {total}")
        print(f"Casos com Age > 40: {casos}")
        print(f"Probabilidade: {prob:.4f} ({prob*100:.2f}%)")

    elif opcao == "b":
        # Questão 2b - Probabilidade de BodyFat > 20%
        casos = len(df[df["BodyFat"] > 20])
        prob = casos / total
        print("\n--- Questão 2b ---")
        print(f"Total de casos: {total}")
        print(f"Casos com BodyFat > 20%: {casos}")
        print(f"Probabilidade: {prob:.4f} ({prob*100:.2f}%)")

    elif opcao == "c":
        # Questão 2c - Probabilidade de BodyFat > 20% e Age > 40
        casos = len(df[(df["BodyFat"] > 20) & (df["Age"] > 40)])
        prob = casos / total
        print("\n--- Questão 2c ---")
        print(f"Total de casos: {total}")
        print(f"Casos com BodyFat > 20% e Age > 40: {casos}")
        print(f"Probabilidade: {prob:.4f} ({prob*100:.2f}%)")

    elif opcao == "d":
        # Questão 2d - Probabilidade condicional: BodyFat > 20% dado Age > 40
        condicao = df[df["Age"] > 40]
        total_cond = len(condicao)
        casos_cond = len(condicao[condicao["BodyFat"] > 20])
        prob_cond = casos_cond / total_cond
        print("\n--- Questão 2d ---")
        print(f"Total de casos com Age > 40: {total_cond}")
        print(f"Casos com BodyFat > 20% e Age > 40: {casos_cond}")
        print(f"Probabilidade condicional: {prob_cond:.4f} ({prob_cond*100:.2f}%)")

    else:
        print("Opção inválida. Escolha 'a', 'b', 'c', 'd' ou 's'.")

# ---------------- MENU EM LOOP ----------------
while True:
    print("\nQuestão 2 - Escolha a opção:")
    print("a) Probabilidade de Age > 40")
    print("b) Probabilidade de BodyFat > 20%")
    print("c) Probabilidade de BodyFat > 20% e Age > 40")
    print("d) Probabilidade condicional (BodyFat > 20% dado Age > 40)")
    print("s) Sair")

    opcao = input("Digite a opção desejada (a, b, c, d ou s): ").lower()

    if opcao == "s":
        print("Menu encerrado!")
        break
    else:
        questao2(opcao)