from dados import produtos
from funcoes import (adicionar_produto, atualizar_produto, buscar_produto,
                     mostrar_menu, mostrar_produtos, ordenar_alfabeticamente,
                     ordenar_por_preco_crescente,
                     ordenar_por_preco_decrescente, remover_produto,
                     ler_preco)

# Executar o programa.
while True:
    mostrar_menu()
    opcao = input('Escolha uma opção:')
    print()
    if opcao == '1':
        mostrar_produtos(produtos)

    elif opcao == '2':
        produtos = ordenar_por_preco_crescente(produtos)
        mostrar_produtos(produtos)

    elif opcao == '3':
        produtos = ordenar_por_preco_decrescente(produtos)
        mostrar_produtos(produtos)

    elif opcao == '4':
        produtos = ordenar_alfabeticamente(produtos)
        mostrar_produtos(produtos)

    elif opcao == '5':
        nome = input('Digite o nome do produto: ')
        produto = buscar_produto(produtos, nome)
        if produto:
            print(f'\nNome: {produto["nome"]}, Preço: {produto["preco"]}')
            print('-' * 30)
        else:
            print('Produto nao encontrado.')

    elif opcao == '6':
        nome = input('Digite o nome do produto: ')
        if remover_produto(produtos, nome):
            print('Produto removido com sucesso.')
        else:
            print('Produto nao encontrado.')

    elif opcao == '7':
        nome = input('Digite o nome do produto: ')
        preco = ler_preco()
        adicionar_produto(produtos, {'nome': nome, 'preco': preco})
        print('Produto adicionado com sucesso.')

    elif opcao == '8':
        nome = input('Digite o nome do produto: ')
        novo_preco = ler_preco('Digite o novo preço do produto: ')
        if atualizar_produto(produtos, nome, novo_preco):
            print('Produto atualizado com sucesso.')
        else:
            print('Produto não encontrado.')
    elif opcao == '9':
        break
    else:
        print('Opcão invalida.')


print(f"{' FIM DO PROGRAMA ':=^30}")
