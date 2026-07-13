"""
Gerador de jogos da lotofacil
Verificar se o numero de jogos é valido
Gera a quantidade de jogos aleatoriamente
Exbi os jogos
"""
import random
from time import sleep

LARGURA = 60

print("=" * LARGURA)
print(f'{"GERADOR DE JOGOS - LOTOFACIL":^{LARGURA}}')
print("=" * LARGURA)


def verificador():
    """ Verifica se o numero de jogos eh valido """
    while True:
        try:
            quantidade_jogos = int(input("Digite o número de jogos: "))
            if quantidade_jogos > 0:
                return quantidade_jogos
            else:
                print("⚠ Digite um número maior que zero!")
        except ValueError:
            print("⚠ Entrada inválida! Digite um número inteiro!")


def gerador_jogos(num):
    """ Gera 15 números aleatórios para cada jogo """
    for jogo in range(num):
        numeros = random.sample(range(1, 26), 15)
        print(f'Jogo {jogo + 1}:\n{sorted(numeros)}')
        print("-" * LARGURA)
        sleep(1)


frase = "Boa Sorte!"


def animar_texto(frase):
    for i in range(len(frase) + 1):
        print(f"\r{'='*24} {frase[:i]:<10} {'='*24}", end="", flush=True)
        sleep(0.3)


def exibir_jogos():
    gerador_jogos(verificador())
    animar_texto(frase)


if __name__ == "__main__":
    exibir_jogos()
