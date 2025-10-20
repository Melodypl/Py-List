a = float(input("Digite o lado A: "))
b = float(input("Digite o lado B: "))
c = float(input("Digite o lado C: "))


if a < b + c and b < a + c and c < a + b:
    print("Forma um triângulo!")
    
    if a == b == c:
        print("Tipo: Equilátero")
    elif a == b or b == c or a == c:
        print("Tipo: Isósceles")
    else:
        print("Tipo: Escaleno")
else:
    print("Os valores NÃO formam um triângulo ")
