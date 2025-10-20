a = float(input("Digite o lado A: "))
b = float(input("Digite o lado B: "))
c = float(input("Digite o lado C: "))

if a < b + c and b < a + c and c < a + b:
    print("Os lados formam um triângulo ")
else:
    print("Os lados NÃO formam um triângulo ")
