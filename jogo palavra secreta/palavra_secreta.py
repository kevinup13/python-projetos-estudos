import os

print(f'{" JOGO DA PALAVRA SECRETA ":=^50}')

palavra_secreta = "GARAGEM"
letras_acertadas = []
letras_digitadas = []

while True:
    letra_digitada = input("\nDigite uma letra: ").upper()

    if len(letra_digitada) != 1:
        print("Digite apenas uma letra!")
        continue

    if not letra_digitada.isalpha():
        print("Digite apenas letras!")
        continue

    if letra_digitada in letras_digitadas:
        print("Você já digitou essa letra!")
        continue

    letras_digitadas.append(letra_digitada)

    if letra_digitada in palavra_secreta:
        letras_acertadas.append(letra_digitada)
    else:
        print(f"A palavra não possui a letra '{letra_digitada}'!")

    palavra_formada = ""

    for letra in palavra_secreta:
        if letra in letras_acertadas:
            palavra_formada += letra
        else:
            palavra_formada += " _ "

    print(" ".join(palavra_formada))

    if palavra_formada == palavra_secreta:
        os.system("cls")
        print(f'Parabéns! Você acertou a palavra {palavra_secreta}!')
        break


print("Fim do jogo")
