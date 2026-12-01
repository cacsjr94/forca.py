# Forca em Python (Pygame)

Projeto prático da disciplina **Programação em Python**.

## Integrantes do trio

- Integrante 1: ______________________________
- Integrante 2: ______________________________
- Integrante 3: ______________________________

## Objetivo do jogo

Descobrir a palavra secreta antes que o boneco da forca fique completo.
O jogador escolhe letras e recebe uma dica e a categoria da palavra para
ajudar na descoberta.

## Regras

1. A palavra é sorteada de um banco com 20 palavras de temas variados.
2. Cada letra certa vale **10 pontos**.
3. Cada letra errada desenha uma parte do boneco. O limite é definido pela
   constante `MAX_ERROS` (valor padrão: **6**).
4. Ao vencer, o jogador ganha `BONUS_POR_ERRO_RESTANTE` pontos por erro que
   ainda não cometeu (valor padrão: **5**).
5. Letras repetidas não contam como erro.
6. Toda partida terminada (vitória ou derrota) é gravada em `historico.txt`.
7. O menu **Histórico** mostra as últimas 8 partidas registradas.

## Personalidade do boneco

O boneco conversa com o jogador por meio de balões de fala:

- **Ao acertar:** frases de incentivo (sorteadas entre várias opções).
- **Ao errar:** frases de reclamação, como *"Quer me matar, é amigo?"*.
- **Ao repetir uma letra:** o boneco avisa que a letra já foi tentada.
- **Ao vencer:** o boneco aparece com expressão feliz e agradece pelo esforço.
- **Ao perder:** o boneco aparece com olhos de "X" e diz *"Esperava mais de você... Adeus."*

As frases aparecem em balões e o boneco muda de expressão conforme a partida.
Elas ficam nas tuplas `FRASES_ERRO`, `FRASES_ACERTO`, `FRASES_REPETIDA`,
`FRASE_VITORIA` e `FRASE_DERROTA`, no início do `main.py`, e podem ser
trocadas livremente (mantenha-as curtas para caber no balão).

## Controles

- **Mouse:** clique nos botões do menu e nas letras do teclado na tela.
- **Teclado do computador:** digite as letras de A a Z.
- **ESC:** volta ao menu.
- **Fechar a janela:** encerra o jogo com segurança.

## Como executar

Requisitos: **Python 3.10 a 3.13** e a biblioteca **Pygame 2.6**.

### Instalação passo a passo

1. **Instale o Python** (3.10 ou superior) em https://www.python.org/downloads/
   - No Windows, marque a opção **"Add python.exe to PATH"**.
2. **Abra um terminal** (PowerShell ou Prompt de Comando) e confira a versão:
   ```bash
   python --version
   ```
3. **Entre na pasta do projeto:**
   ```bash
   cd C:\Users\User\Desktop\projeto_py
   ```
4. **Instale o Pygame (uma vez só):**
   ```bash
   python -m pip install pygame
   ```
5. **Execute o jogo:**
   ```bash
   python main.py
   ```

### Verificação rápida

- Se tudo estiver certo, abre uma janela 900×650 com o menu.
- Se o Pygame não estiver instalado, o jogo fecha com uma mensagem explicando
  como instalar, em vez de um erro técnico.
- Para rodar os testes (opcional):
  ```bash
  python "C:\Users\User\AppData\Local\Temp\opencode\test_forca.py"
  ```

### Observações sobre a versão do Python

- O código usa apenas recursos antigos da linguagem e funciona desde o Python 3.6.
- A recomendação de 3.10 a 3.13 é por causa do Pygame: a versão 2.6.1 tem
  pacotes prontos para Windows até o Python 3.13.
- No Python 3.14 ou mais novo, use `python -m pip install pygame-ce` — é
  compatível e o `import pygame` continua igual.

## Estrutura dos arquivos

```
projeto_py/
├── main.py          # código-fonte completo do jogo
├── historico.txt    # gerado/atualizado automaticamente
└── README.md        # este arquivo
```

> A pasta `__pycache__` pode aparecer ao rodar testes que fazem `import main`.
> Ela guarda o bytecode `.pyc` gerado automaticamente pelo Python, não faz
> parte do código-fonte e pode ser apagada antes da entrega.

O `historico.txt` guarda uma partida por linha, com os campos separados por
ponto e vírgula (`;`). A especificação de cada campo é:

| Campo | O que significa | Exemplo |
|---|---|---|
| **Data/hora** | Momento em que a partida terminou | `30/11/2026 14:32` |
| **Palavra** | Palavra secreta da partida | `PYTHON` |
| **Resultado** | Se o jogador venceu ou perdeu | `VITORIA` ou `DERROTA` |
| **Erros** | Quantidade de letras erradas (0 a 6) | `1` |
| **Pontuação** | Total de pontos ao final da partida | `65` |

Formato da linha:

```
data/hora;palavra;resultado;erros;pontuação
```

Exemplo:

```
30/11/2026 14:32;PYTHON;VITORIA;1;65
```

> O arquivo grava `VITORIA` sem acento para facilitar a leitura pelo programa;
> a tela de histórico mostra `VITÓRIA`. A mesma especificação aparece na
> própria tela de histórico, abaixo da tabela.

## Conferência dos requisitos obrigatórios

### Conteúdos obrigatórios

| Conteúdo | Onde está em `main.py` | Exemplo concreto |
|---|---|---|
| `if/elif/else` | `tratar_clique`, `tratar_tecla`, `jogar_letra`, `verificar_fim`, `desenhar_forca`, `desenhar_tela` | Escolher a tela; decidir se a letra existe na palavra; verificar vitória/derrota |
| `while` | `main()` | `while rodando:` mantém a janela aberta até o jogador sair |
| `for` | `criar_botoes_letras`, `desenhar_palavra`, `desenhar_forca`, `desenhar_teclado`, `desenhar_historico`, `tratar_clique` | Percorrer as 26 letras, as letras da palavra e as linhas do histórico |
| Listas | `PALAVRAS`, `LETRAS`, `PARTES_CORPO`, `partida["letras"]` | Banco de palavras; letras já tentadas; partes do boneco |
| Tuplas | Cores RGB, `PARTES_CORPO`, `colunas` do histórico, `caixas` do painel | `("linha", (330, 260), (330, 360))`; `(90, 170, 255)` |
| Dicionários | `PALAVRAS`, `partida`, `BOTOES_LETRAS`, `fontes`, `interpretar_linha` | `{"palavra": "PYTHON", "dica": "...", "categoria": "..."}` |
| Funções | 26 funções próprias | `iniciar_partida`, `jogar_letra`, `salvar_resultado`, `desenhar_balao` |
| Arquivos | `salvar_resultado` e `carregar_historico` | `open(..., "a")` grava; `open(..., "r")` lê o `historico.txt` |

### Requisitos do jogo

| # | Requisito | Como foi atendido |
|---|---|---|
| 1 | Menu inicial com iniciar, instruções e sair | Tela `menu` com os botões **JOGAR**, **INSTRUÇÕES**, **HISTÓRICO** e **SAIR** |
| 2 | Interação com o jogador e regras/objetivos definidos | Teclado na tela + teclado físico; dica e categoria; regras na tela de instruções e no README |
| 3 | Estruturas condicionais controlando decisões | `if/elif/else` no menu, na letra digitada, no fim da partida e nas telas |
| 4 | `while` e `for` coerentes com a lógica | `while` no loop principal; `for` ao desenhar letras, boneco e histórico |
| 5 | Listas e tuplas para organizar dados | Listas de palavras/letras; tuplas de cores, partes do corpo e colunas |
| 6 | Dicionários para informações relacionadas | Cada palavra, o estado da partida, os botões e as fontes |
| 7 | Pelo menos três funções criadas pelo grupo | 26 funções próprias, separadas por responsabilidade |
| 8 | Salvar informações em arquivo `.txt` | `salvar_resultado` grava data, palavra, resultado, erros e pontos |
| 9 | Consultar resultados/pontuação/histórico | Tela **HISTÓRICO** lê o arquivo e mostra as últimas partidas |
| 10 | Tratar entradas inválidas sem encerrar | Clique fora, letra repetida, tecla inválida, arquivo ausente e linha corrompida |

## Perguntas da defesa

> As respostas abaixo são uma base. Cada integrante deve adaptar a
> **Pergunta 2** e a **Pergunta 3** para a parte que realmente desenvolveu.

### Pergunta 1 — Quais estruturas ou conceitos de Python você utilizou diretamente?

Utilizamos **condicionais** (`if/elif/else`) para controlar o menu, a validação
das letras e o fim da partida; **`while`** no laço principal da janela e
**`for`** para percorrer letras, partes do boneco e linhas do histórico.
Organizamos os dados com **listas** (banco de palavras, letras tentadas),
**tuplas** (cores RGB, partes do corpo, colunas da tabela) e **dicionários**
(cada palavra, o estado da partida, os botões e as fontes). O jogo tem
**26 funções** próprias e usa **manipulação de arquivos** para gravar e ler o
`historico.txt`. Também usamos `random.choice` para sortear palavras e frases,
`datetime` para a data/hora, `try/except` para tratar falhas de arquivo,
f-strings para montar textos e a biblioteca **Pygame** para a interface.

### Pergunta 2 — Qual foi a maior dificuldade encontrada durante o desenvolvimento?

A maior dificuldade foi **separar a lógica do jogo da interface gráfica**: o
Pygame precisa redesenhar a tela várias vezes por segundo, então não podíamos
usar `input()` nem laços que travassem a janela. Também tivemos que garantir
que o jogo não quebrasse com **entradas inválidas** (clique fora dos botões,
letra repetida, tecla que não é letra) nem com problemas no **arquivo de
histórico** (arquivo inexistente ou linha corrompida). Por fim, ajustar o
layout para o boneco, o balão de fala e o painel de resultado conviverem sem
sobreposição exigiu várias rodadas de teste visual.

### Pergunta 3 — Como você contribuiu para resolver essa dificuldade?

Dividimos o projeto em funções pequenas e com responsabilidade única, o que
permitiu testar a lógica **sem abrir a janela** (usando o driver `dummy` do
SDL). Criamos um script de testes que simula cliques e teclas e verifica
vitória, derrota, letra repetida, clique inválido e leitura/escrita do
arquivo. Para o visual, geramos capturas de tela de cada estado e revisamos
posições e tamanhos de fonte. No arquivo, usamos `try/except` e ignoramos
linhas inválidas, garantindo que o jogo continue funcionando mesmo com dados
corrompidos. Cada integrante ficou responsável por uma frente (lógica,
desenho/interface e arquivos/testes), mas todos revisaram o código completo
para a defesa individual.

## Tratamento de entradas inválidas

- **Clique fora dos botões:** é ignorado e o jogo mostra um aviso.
- **Letra repetida:** não conta como erro.
- **Tecla que não é letra:** é ignorada sem alterar a partida.
- **Fechar a janela:** o programa encerra com `pygame.quit()`.
- **Linhas inválidas no `historico.txt`:** são ignoradas na exibição.
- **Falha ao gravar o arquivo:** o jogo continua e avisa na tela de resultado.

Para zerar o histórico, basta apagar o conteúdo de `historico.txt`.

## Alterações que o professor pode pedir ao vivo

As configurações ficam no topo do `main.py`:

| Pedido | O que alterar |
|---|---|
| Mudar o número de tentativas | `MAX_ERROS = 6` |
| Mudar a pontuação por acerto | `PONTOS_POR_ACERTO = 10` |
| Mudar o bônus de vitória | `BONUS_POR_ERRO_RESTANTE = 5` |
| Acrescentar uma palavra | adicionar um dicionário na lista `PALAVRAS` |
| Mostrar mais partidas no histórico | `LIMITE_HISTORICO = 8` |

## Divisão sugerida do trio

| Integrante | Responsabilidade |
|---|---|
| Aluno 1 | Lógica do jogo: estados, regras, condicionais, laços e pontuação |
| Aluno 2 | Estruturas de dados: listas, tuplas, dicionários e funções de desenho |
| Aluno 3 | Arquivos e integração: `historico.txt`, tela de histórico, testes e README |

Todos os integrantes devem testar o jogo e saber explicar o código completo,
pois a defesa é individual.

## Checklist antes da entrega

- [ ] O jogo abre e funciona sem erros.
- [ ] O menu e as instruções estão claros.
- [ ] As regras e os objetivos estão definidos.
- [ ] Todos os conteúdos obrigatórios foram utilizados.
- [ ] O `historico.txt` é criado e consultado corretamente.
- [ ] Os três integrantes participaram dos testes.
- [ ] Todos conseguem explicar o funcionamento do código.
- [ ] Código-fonte e arquivos estão organizados para entrega.
