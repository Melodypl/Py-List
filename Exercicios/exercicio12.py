distancia = float(input("Digite a distância percorrida (em km): "))
litros = float(input("Digite a quantidade de litros de gasolina consumidos: "))

if litros <= 0:
    print("Quantidade de litros inválida")
else:
    consumo = distancia / litros
    print(f"\nConsumo: {consumo:.2f} km/l")

    if consumo < 8:
        print("Mensagem: Venda o carro!")
    elif 8 <= consumo <= 12:
        print("Mensagem: Econômico!")
    else:
        print("Mensagem: Super econômico!")
