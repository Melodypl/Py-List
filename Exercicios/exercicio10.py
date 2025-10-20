num = int(input("Digite um número inteiro menor que 1000: "))

if num < 0 or num >= 1000:
    print("Número inválido ❌")
else:
    centenas = num // 100
    dezenas = (num % 100) // 10
    unidades = num % 10

    partes = []
    if centenas > 0:
        partes.append(f"{centenas} centena{'s' if centenas > 1 else ''}")
    if dezenas > 0:
        partes.append(f"{dezenas} dezena{'s' if dezenas > 1 else ''}")
    if unidades > 0:
        partes.append(f"{unidades} unidade{'s' if unidades > 1 else ''}")

    if len(partes) > 1:
        resultado = ", ".join(partes[:-1]) + " e " + partes[-1]
    else:
        resultado = partes[0]

    print(f"{num} = {resultado}")
