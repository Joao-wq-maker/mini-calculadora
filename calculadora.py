while True:
    print("=== CALCULADORA ===")

    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    operacao = input("Escolha (+, -, *, /): ")

    if operacao == "+":
        print("Resultado:", numero1 + numero2)

    elif operacao == "-":
        print("Resultado:", numero1 - numero2)

    elif operacao == "*":
        print("Resultado:", numero1 * numero2)

    elif operacao == "/":
        print("Resultado:", numero1 / numero2)

    else:
        print("Operação inválida")

    continuar = input("Quer continuar? (s/n): ")

    if continuar == "n":
        break