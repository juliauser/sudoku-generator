# Sudoku Generator

Gerador de sudoku com interface gráfica simples (Tkinter) construído em python puro. 

A dificuldade do jogo é controlada pela quantidade de números iniciais (givens) e pela verificação de unidade da solução.

## Funcionalidades

- algoritmo de backtracking para gerar tabuleiros, depois, remove números garantindo que o puzzle tenha apenas uma solução.

- dificuldades: easy, intermediate, hard, expert, impossible.

- validação do resultado e botão resolver (para exibir o tabuleiro completo).

## Arquitetura do projeto

- generate_full_board(): cria o tabuleiro 9x9 válido e completo

- count_solutions(): usa backtracking para garantir que o tabuleiro tenha apenas uma solução.

## Como Executar

O projeto requer apenas o Python e a biblioteca padrão tkinter (que geralmente já vem instalada com o Python).

### Pré-requisitos

`Python 3.x`

## Passos de Execução

Salve todo o código em um arquivo único (ex: sudoku_game.py).

Abra o terminal ou PowerShell no diretório onde o arquivo foi salvo.

Execute o script Python:

```
python sudoku_game.py
```

Uma janela do Tkinter será aberta, exibindo o tabuleiro.

## Mapeamento de Dificuldade

A dificuldade é controlada pelo número alvo de células que permanecem preenchidas (givens):

| Dificuldade | Números Iniciais (Givens) | Nível de Desafio |
| :---         |     :---:      |          ---: |
| EASY | ~40     | Ideal para iniciantes, requer técnicas de eliminação simples.    |
| INTERMEDIATE | ~32       | Bom desafio, introduzindo a necessidade de anotações e lógica.      |
| HARD     | ~27       | Exige técnicas avançadas e visão de longo alcance.     |
| EXPERT     | ~23       | Puzzles muito desafiadores, forçando o uso de técnicas complexas.     |
| IMPOSSIBLE     | ~18       | Puzzles mais raros, perto do limite mínimo de 17 células para garantir unicidade.     |