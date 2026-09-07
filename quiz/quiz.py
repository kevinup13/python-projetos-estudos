# Exercício - sistema de perguntas e respostas


perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?',
        'Opções': ['4', '5', '2', '1'],
        'Resposta': '5',
    },
]


while True:
    try:
        acertos = 0
        for pergunta in perguntas:
            print(f'Pergunta: {pergunta["Pergunta"]}')
            for i, opcao in enumerate(pergunta['Opções']):
                print(f'{i}) {opcao}')
            resposta = int(input('Resposta: '))

            if pergunta['Resposta'] == pergunta['Opções'][resposta]:
                print('Acertou!')
                acertos += 1
            else:
                print('Errou! A resposta correta era:')
                print(f'{pergunta["Opções"].index(pergunta["Resposta"])}) {pergunta["Resposta"]}')
        print("Score:")
        print(f'Acertos: {acertos} | Erros: {len(perguntas)}')
        break
    except (ValueError, IndexError):
        print('Opção inválida, escolha uma das opções disponíveis')
