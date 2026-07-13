# 🎲 Gerador de Jogos da Lotofácil

Projeto desenvolvido em Python com o objetivo de praticar os principais fundamentos da linguagem por meio da criação de um gerador de jogos aleatórios para a Lotofácil.

Durante o desenvolvimento, o foco não foi apenas fazer o programa funcionar, mas também aplicar boas práticas de organização do código, modularização, tratamento de exceções e reutilização de funções.

---

# 📖 Sobre o projeto

O programa solicita ao usuário a quantidade de jogos que deseja gerar, valida a entrada informada e cria jogos aleatórios contendo 15 números distintos, ordenados em ordem crescente.

Ao final da execução, uma pequena animação é exibida no terminal como mensagem de encerramento.

---

# 🎯 Objetivos de aprendizagem

Este projeto foi desenvolvido para consolidar conhecimentos sobre:

* Estruturação de programas em Python
* Criação e utilização de funções
* Modularização do código
* Tratamento de exceções
* Manipulação de listas
* Geração de números aleatórios
* Organização e legibilidade do código
* Boas práticas de programação

---

# ⚙️ Funcionalidades

* Validação da quantidade de jogos informada pelo usuário.
* Tratamento de entradas inválidas.
* Geração de jogos sem números repetidos.
* Ordenação automática dos números.
* Exibição organizada dos jogos.
* Pequena animação de encerramento utilizando impressão caractere por caractere.

---

# 🛠️ Tecnologias utilizadas

* Python 3.13.14
* Biblioteca `random`
* Biblioteca `time`

---

# 📚 Conceitos praticados

Durante este projeto foram utilizados os seguintes conceitos da linguagem Python:

### Estruturas básicas

* Variáveis
* Constantes
* Tipos de dados
* Operadores

### Estruturas de controle

* Estruturas condicionais (`if`, `else`)
* Estruturas de repetição (`for`, `while`)

### Funções

* Criação de funções
* Parâmetros
* Retorno de valores (`return`)
* Reutilização de código

### Tratamento de erros

* `try`
* `except`
* `ValueError`

### Manipulação de listas

* Criação de listas
* Ordenação utilizando `sorted()`

### Biblioteca Random

* `random.sample()`

### Biblioteca Time

* `sleep()`

### Formatação de saída

* f-strings
* Alinhamento de texto
* Impressão sem quebra de linha (`end=""`)
* Atualização imediata da saída (`flush=True`)

---

# 📂 Estrutura do projeto

```text
gerador-lotofacil/
│
├── main.py
└── README.md
```

---

# ▶️ Como executar

1. Clone este repositório.

2. Execute o arquivo principal:

```bash
python main.py
```

1. Informe a quantidade de jogos desejada.

2. O programa irá gerar os jogos automaticamente.

---

# 💻 Exemplo de execução

```text
============================================================
                GERADOR DE JOGOS - LOTOFÁCIL
============================================================

Digite o número de jogos: 3

Jogo 1:
[1, 3, 5, 6, 8, 9, 10, 11, 13, 15, 17, 19, 20, 23, 25]
------------------------------------------------------------

Jogo 2:
[2, 4, 5, 7, 8, 10, 12, 14, 16, 17, 18, 19, 21, 24, 25]
------------------------------------------------------------

Jogo 3:
[1, 2, 4, 6, 7, 9, 11, 13, 15, 16, 18, 20, 21, 22, 24]
------------------------------------------------------------

======================== Boa Sorte! ========================
```

---

# 🧠 Desafios encontrados

Durante o desenvolvimento, alguns pontos foram estudados e refatorados para melhorar a qualidade do código:

* Validação de entradas utilizando tratamento de exceções.
* Organização do programa em funções com responsabilidade única.
* Eliminação de código repetido.
* Utilização de constantes para evitar valores "mágicos".
* Ordenação dos números antes da exibição.
* Criação de uma animação simples no terminal utilizando `sleep()`.

---

# 🚀 Possíveis melhorias

Este projeto pode evoluir futuramente com novas funcionalidades, como:

* Salvar os jogos em um arquivo `.txt`.
* Exportar os jogos para PDF.
* Permitir escolher diferentes modalidades de loteria.
* Criar uma interface gráfica.
* Desenvolver uma versão Web utilizando Flask ou Django.
* Adicionar testes automatizados.
* Criar uma versão orientada a objetos.

---

# 📖 Aprendizados

Este projeto reforçou conceitos fundamentais da linguagem Python e mostrou a importância da organização do código desde os primeiros programas.

Além da implementação da lógica principal, também foi uma oportunidade para praticar boas práticas de programação, legibilidade, modularização e documentação.

---

# 👨‍💻 Autor

**Kevin Lopes**

Estudante de Engenharia de Software, desenvolvendo projetos para consolidar conhecimentos em Python e construir um portfólio profissional voltado para Engenharia de Software e Desenvolvimento Full Stack.
