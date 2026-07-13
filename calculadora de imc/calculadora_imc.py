# CALCULADORA DO IMC

LARGURA = 50  # Largura da borda

print("=" * LARGURA)
print(f'{"CALCULADORA DO IMC":^{LARGURA}}')
print("=" * LARGURA)

# Solicita entrada do peso e altura
peso = None
altura = None


# Valida entrada
while peso is None or altura is None:
    try:
        if peso is None:
            peso = float(input("Digite seu peso: ").strip()) 
            if peso <= 0:
                print("Entrada inválida. O peso deve ser maior que zero.")
                peso = None
 
        if altura is None:
            altura = float(input("Digite sua altura: ").strip())
            if altura <= 0:
                print("Entrada inválida. A altura deve ser maior que zero.")
                altura = None
    except ValueError:
        print("Entrada inválida. Por favor, digite um número válido.")


# Calcula o IMC
def calc_imc(peso, altura):
    """
    Calcula e retorna o IMC com base no peso e altura fornecidos.
    """
    return peso / (altura ** 2)


imc = calc_imc(peso, altura)


# Classifica o IMC
def classificar_imc(imc):
    if imc < 18.5:
        return 'Abaixo do peso'
    elif 18.5 <= imc < 25:
        return 'Peso normal'
    elif 25 <= imc < 30:
        return 'Sobrepeso'
    elif 30 <= imc < 35:
        return 'Obesidade Grau I'
    elif 35 <= imc < 40:
        return 'Obesidade Grau II'
    else:
        return 'Obesidade Grau III (mórbida)'


# Exibe resultado
print("=" * LARGURA)
print(f'{"RESULTADO DO IMC":^{LARGURA}}')
print("=" * LARGURA)

print(f'{"Peso":.<15}: {peso:.2f} kg')
print(f'{"Altura":.<15}: {altura:.2f} m')
print(f'{"IMC":.<15}: {imc:.2f}')
print(f'{"Classificação":.<15}: {classificar_imc(imc)}')

print("=" * LARGURA)