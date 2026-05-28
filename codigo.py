print("==============================================")
print(" SISTEMA DE ANÁLISE DE HÁBITOS SAUDÁVEIS")
print(" Baseado em recomendações gerais de saúde")
print("==============================================\n")

nome = input("Digite seu nome: ")

print("\nResponda as perguntas abaixo:\n")

sono = float(input("Quantas horas você dorme por noite? "))
atividade = int(input("Quantos minutos de atividade física você pratica por semana? "))
sentado = float(input("Quantas horas por dia você permanece sentado? "))
agua = int(input("Quantos copos de água você bebe por dia? "))
frutas = int(input("Quantas porções de frutas e vegetais você consome por dia? "))
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros, por exemplo 1.70: "))
fuma = input("Você fuma? Digite sim ou não: ").lower()
alcool = int(input("Quantas vezes por semana você consome bebida alcoólica? "))
estresse = int(input("De 1 a 10, qual seu nível médio de estresse? "))

imc = peso / (altura ** 2)

print("\n==============================================")
print(f" RESULTADO DA ANÁLISE DE {nome.upper()}")
print("==============================================\n")

if sono >= 7 and sono <= 9:
    print("Sono: adequado.")
else:
    print("Sono: fora do recomendado. O ideal para adultos geralmente é entre 7 e 9 horas por noite.")

if atividade >= 150:
    print("Atividade física: adequada.")
else:
    print("Atividade física: abaixo do recomendado. O ideal é praticar pelo menos 150 minutos por semana.")

if sentado <= 6:
    print("Sedentarismo: tempo sentado dentro de um limite aceitável.")
else:
    print("Sedentarismo: tempo sentado elevado. É recomendado fazer pausas e se movimentar mais.")

if agua >= 8:
    print("Consumo de água: adequado.")
else:
    print("Consumo de água: abaixo do ideal. Tente aumentar sua ingestão diária de água.")

if frutas >= 5:
    print("Alimentação: adequada em frutas e vegetais.")
else:
    print("Alimentação: baixo consumo de frutas e vegetais.")

print(f"IMC: {imc:.2f}")

if imc < 18.5:
    print("Classificação do IMC: abaixo do peso.")
elif imc < 25:
    print("Classificação do IMC: peso normal.")
elif imc < 30:
    print("Classificação do IMC: sobrepeso.")
else:
    print("Classificação do IMC: obesidade.")

if fuma == "sim":
    print("Tabagismo: atenção. O uso de tabaco é prejudicial à saúde.")
else:
    print("Tabagismo: não fumante.")

if alcool == 0:
    print("Consumo de álcool: não informado consumo semanal.")
elif alcool <= 2:
    print("Consumo de álcool: consumo baixo informado.")
else:
    print("Consumo de álcool: consumo frequente. É importante ter atenção aos riscos.")

if estresse <= 4:
    print("Estresse: nível baixo.")
elif estresse <= 7:
    print("Estresse: nível moderado.")
else:
    print("Estresse: nível elevado. É importante buscar descanso, lazer e apoio se necessário.")

print("\n==============================================")
print(" OBSERVAÇÃO")
print("==============================================")
print("Este sistema tem finalidade educativa e não substitui avaliação médica ou nutricional.")
print("Procure um profissional de saúde para orientações personalizadas.")