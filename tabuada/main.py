'''
Início 03/05/2021
Atualizado 09/07/2026
'''
from time import sleep

import funcoes

LARGURA = 50  # Largura da borda

print("=" * LARGURA)
print(f'{"MINHA PRIMEIRA TABUADA - PYTHON":^{LARGURA}}')
print("=" * LARGURA)


def menu():
    print(f'{"ESCOLHA UMA OPÇÃO":^{LARGURA}}')
    print('[1] Soma [2] Subtração [3] Multiplicação [4] Divisão [5] Sair\n')


def verificador_opcao():
    while True:
        try:
            option = int(input('Opção: '))

            if 1 <= option <= 5:
                return option

            else:
                print('Opção inválida. Por favor, escolha um número de 1 a 5.')
                sleep(1)

        except ValueError:
            print('Opção inválida. Por favor, escolha um número de 1 a 5.')
            sleep(1)


def main():
    while True:
        menu()
        numero = verificador_opcao()
        if numero == 5:
            print('Saindo...')
            sleep(1)
            print('=' * LARGURA)
            print('Fim do programa.')
            break

        while True:
            try:
                num = int(input('Digite o número para a tabuada: '))
                if num > 0:
                    break
                else:
                    print('Por favor, digite um número maior que zero.')
                    sleep(1)

            except ValueError:
                print('Por favor, digite um número.')
                sleep(1)
        
        print('=' * LARGURA)
        if numero == 1:
            print(f'{"SOMA DE: " + str(num):^{LARGURA}}')
            funcoes.soma(num)
        elif numero == 2:
            print(f'{"SUBTRAÇÃO DE: " + str(num):^{LARGURA}}')
            funcoes.subtracao(num)
        elif numero == 3:
            print(f'{"MULTIPLICAÇÃO DE: " + str(num):^{LARGURA}}')
            funcoes.multiplicacao(num)
        elif numero == 4:
            print(f'{"DIVISÃO DE: " + str(num):^{LARGURA}}')
            funcoes.divisao(num)
        
        print('=' * LARGURA)
        print(f'{"Retornando ao menu":^{LARGURA}}')
        print('--' * (LARGURA // 2))
        sleep(1)


if __name__ == '__main__':
    main()
