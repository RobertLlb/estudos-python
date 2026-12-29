print("=== Calculadora de orçamento mensal ===")

receita = float(input("Quanto você ganha por mês? R$ "))
moradia = float(input("Gasto com moradia: R$ "))
alimentacao = float(input("Gasto com alimentação: R$ "))
transporte = float(input("Gasto com transporte: R$ "))
outros = float(input("Outros gastos: R$ "))

total_gastos = moradia + alimentacao + transporte + outros
sobra = receita - total_gastos
percentual_guardado = (sobra / receita) * 100

print(f"\nTotal de gastos: R$ {total_gastos:.2f}")
print(f"Sobra no mês: R$ {sobra:.2f}")
print(f"Você guarda {percentual_guardado:.1f}% da sua renda.")

if sobra < 0:
    print("Situação: no vermelho. Você gasta mais do que ganha.")
elif percentual_guardado >= 20:
    print("Situação: saudável. Você guarda uma boa parte da renda.")
elif percentual_guardado >= 10:
    print("Situação: razoável, mas dá para guardar mais.")
else:
    print("Situação: apertada. Qualquer imprevisto vira dívida.")