# Mostrar menu de opções.
def mostrar_menu():
    print('\n1 - Mostrar todos os produtos.')
    print('2 - Ordenar por preço crescente.')
    print('3 - Ordenar por preço decrescente.')
    print('4 - Ordenar alfabeticamente pelo nome.')
    print('5 - Buscar produto pelo nome.')
    print('6 - Remover produto pelo nome.')
    print('7 - Adicionar produto.')
    print('8 - Atualizar produto pelo nome.')
    print('9 - Sair.\n')


# Mostrar todos os produtos.
def mostrar_produtos(produtos):
    if not produtos:
        print('Nenhum produto cadastrado.')
        return
    for produto in produtos:
        print(f'Nome: {produto["nome"]}, Preço: R${produto["preco"]:.2f}')
        print('-' * 30)


# Ordenar por preço crescente.
def ordenar_por_preco_crescente(produtos):
    return sorted(produtos, key=lambda x: x['preco'])


# Ordenar por preço decrescente.
def ordenar_por_preco_decrescente(produtos):
    return sorted(produtos, key=lambda x: x['preco'], reverse=True)


# Ordenar alfabeticamente pelo nome.
def ordenar_alfabeticamente(produtos):
    return sorted(produtos, key=lambda x: x['nome'])


# Buscar produto pelo nome.
def buscar_produto(produtos, nome):
    for produto in produtos:
        if produto['nome'].lower() == nome.lower():
            return produto
    return None


# Remover produto pelo nome.
def remover_produto(produtos, nome):
    produto = buscar_produto(produtos, nome)
    if produto:
        produtos.remove(produto)
        return True
    return False


# Adicionar produto.
def adicionar_produto(produtos, produto):
    produtos.append(produto)


# Atualizar produto pelo nome.
def atualizar_produto(produtos, nome, novo_preco):
    produto = buscar_produto(produtos, nome)
    if produto:
        produto['preco'] = novo_preco
        return True
    return False


# verifica entrada de preco
def ler_preco(msg='Digite o preço do produto: '):
    while True:
        try:
            novo_preco = float(input(msg))
            if novo_preco <= 0:
                print('Por favor, digite um preço maior que zero.')
                continue
            return novo_preco
        except ValueError:
            novo_preco = input('Entrada inválida! Digite o preço do produto: ')
