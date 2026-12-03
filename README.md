# Forca em Python (Pygame)

Projeto prático da disciplina **Programação em Python**.

## Integrante

- Carlos Correa

## Objetivo do jogo

Descobrir a palavra secreta antes que o boneco da forca fique completo.
No **Fácil**, a categoria e a dica genérica aparecem desde o início. No
**Médio** e no **Difícil**, elas começam escondidas e só são reveladas depois
que o jogador erra **3 letras** (`ERROS_PARA_REVELAR`). As dicas não descrevem
a palavra; servem apenas para indicar o assunto, deixando o desafio maior.

## Regras

1. A palavra é sorteada de um banco com 30 palavras de temas variados:
   10 palavras em cada nível (Fácil, Médio e Difícil).
2. O nível é escolhido no menu, no botão **NÍVEL**, e muda o tamanho das
   palavras e o limite de erros:
   - **Fácil:** palavras de até 6 letras e 6 erros.
   - **Médio:** palavras de 7 a 8 letras e 5 erros.
   - **Difícil:** palavras de 9 letras ou mais e 4 erros.
3. Cada letra certa vale **10 pontos**.
4. Cada letra errada desenha uma parte do boneco. O limite é o do nível
   escolhido (a constante `MAX_ERROS`, padrão **6**, continua valendo para
   chamadas sem nível). Se o boneco completar, a partida termina em derrota.
5. Ao vencer, o jogador ganha `BONUS_POR_ERRO_RESTANTE` pontos por erro que
   ainda não cometeu (valor padrão: **5**).
6. Letras repetidas não contam como erro.
7. No **Médio** e no **Difícil**, a dica e a categoria ficam bloqueadas até
   o jogador cometer **3 erros**. No **Fácil**, aparecem desde o início.
8. Toda partida terminada (vitória ou derrota) é gravada em `historico.txt`.
9. O menu **Histórico** mostra as últimas 8 partidas registradas.

> O nível não é gravado no `historico.txt` para manter o formato de 5 campos
> (`data/hora;palavra;resultado;erros;pontos`).

## Personalidade do boneco

O boneco conversa com o jogador por meio de balões de fala:

- **Ao acertar:** frases de incentivo (sorteadas entre várias opções).
- **Ao errar:** frases de reclamação, como *"Quer me matar, é amigo?"*.
- **Ao repetir uma letra:** o boneco avisa que a letra já foi tentada.
- **Ao vencer:** o boneco aparece com expressão feliz e agradece pelo esforço.
- **Ao perder:** o boneco aparece com olhos de "X", cai e balança enforcado
  antes de dizer *"Esperava mais de você... Adeus."*

As frases aparecem em balões e o boneco muda de expressão conforme a partida.
Elas ficam nas tuplas `FRASES_ERRO`, `FRASES_ACERTO`, `FRASES_REPETIDA`,
`FRASE_VITORIA` e `FRASE_DERROTA`, no início do `main.py`, e podem ser
trocadas livremente (mantenha-as curtas para caber no balão).

O visual segue um tema **noir/mistério**: fundo escuro com holofote e estrelas
piscando, forca de madeira e balão de fala em tom de papel. Cada erro desenha
a parte do boneco com uma pequena animação, e o balão dá um "pop" ao aparecer.
Na derrota, o corpo cai e balança como um pêndulo até parar.

## Controles

- **Mouse:** clique nos botões do menu (incluindo **NÍVEL**, que alterna a
  dificuldade) e nas letras do teclado na tela.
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
| **Erros** | Quantidade de letras erradas (0 até o limite do nível) | `1` |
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
| `if/elif/else` | `tratar_clique`, `tratar_tecla`, `jogar_letra`, `desenhar_forca`, `desenhar_tela` | Escolher a tela; decidir se a letra existe na palavra; verificar vitória/derrota |
| `while` | `main()` | `while rodando:` mantém a janela aberta até o jogador sair |
| `for` | `criar_botoes_letras`, `desenhar_fundo`, `desenhar_palavra`, `desenhar_forca`, `desenhar_teclado`, `desenhar_historico`, `tratar_clique` | Percorrer as 26 letras do alfabeto, as estrelas do fundo, as letras da palavra e as linhas do histórico |
| Listas | `PALAVRAS`, `LETRAS`, `PARTES_CORPO`, `partida["letras"]`, `ESTRELAS` | Banco de palavras; letras já tentadas; partes do boneco; estrelas do fundo |
| Tuplas | Cores RGB, `PARTES_CORPO`, `ESTRELAS`, `colunas` do histórico, `caixas` do painel | `("linha", (330, 260), (330, 360))`; `(x, y, fase, tamanho)`; `(236, 186, 92)` |
| Dicionários | `PALAVRAS`, `DICAS_CATEGORIA`, `DIFICULDADES`, `partida`, `BOTOES_LETRAS`, `fontes`, `interpretar_linha` | `{"palavra": "PYTHON", "categoria": "Tecnologia"}`; `"Tecnologia": "Pense em algo do mundo da tecnologia."` |
| Funções | 33 funções próprias | `iniciar_partida`, `alternar_dificuldade`, `jogar_letra`, `montar_dica`, `calcular_enforcamento` |
| Arquivos | `salvar_resultado` e `carregar_historico` | `open(..., "a")` grava; `open(..., "r")` lê o `historico.txt` |

### Requisitos do jogo

| # | Requisito | Como foi atendido |
|---|---|---|
| 1 | Menu inicial com iniciar, instruções e sair | Tela `menu` com os botões **JOGAR**, **INSTRUÇÕES**, **HISTÓRICO**, **NÍVEL** e **SAIR** |
| 2 | Interação com o jogador e regras/objetivos definidos | Teclado na tela + teclado físico; no Fácil a dica é livre; no Médio/Difícil ela é liberada após 3 erros; regras na tela de instruções e no README |
| 3 | Estruturas condicionais controlando decisões | `if/elif/else` no menu, na letra digitada, no fim da partida e nas telas |
| 4 | `while` e `for` coerentes com a lógica | `while` no loop principal; `for` ao desenhar letras, boneco, estrelas e histórico |
| 5 | Listas e tuplas para organizar dados | Listas de palavras/letras/estrelas; tuplas de cores, partes do corpo e colunas |
| 6 | Dicionários para informações relacionadas | Cada palavra, os níveis, o estado da partida, os botões e as fontes |
| 7 | Pelo menos três funções criadas | 33 funções próprias, separadas por responsabilidade |
| 8 | Salvar informações em arquivo `.txt` | `salvar_resultado` grava data, palavra, resultado, erros e pontos |
| 9 | Consultar resultados/pontuação/histórico | Tela **HISTÓRICO** lê o arquivo e mostra as últimas partidas |
| 10 | Tratar entradas inválidas sem encerrar | Clique fora, letra repetida, tecla inválida, arquivo ausente e linha corrompida |

## Perguntas da defesa

### Pergunta 1 — Quais estruturas ou conceitos de Python você utilizou diretamente?

Utilizei **condicionais** (`if/elif/else`) para controlar o menu, a validação
das letras, a escolha da dificuldade e o fim da partida; **`while`** no laço
principal da janela e **`for`** para percorrer letras, partes do boneco,
estrelas do fundo e linhas do histórico. Organizei os dados com **listas**
(banco de palavras, letras tentadas, estrelas), **tuplas** (cores RGB, partes
do corpo, colunas da tabela) e **dicionários** (cada palavra, as dicas por
categoria, os níveis de dificuldade, o estado da partida, os botões e as
fontes). O jogo tem
**33 funções** próprias e usa **manipulação de arquivos** para gravar e ler o
`historico.txt`. Também usei `random.choice` para sortear palavras e frases,
`datetime` para a data/hora, `math.sin` para o brilho das estrelas,
`try/except` para tratar falhas de arquivo, f-strings para montar textos e a
biblioteca **Pygame** para a interface e as animações.

### Pergunta 2 — Qual foi a maior dificuldade encontrada durante o desenvolvimento?

A maior dificuldade foi **separar a lógica do jogo da interface gráfica**: o
Pygame precisa redesenhar a tela várias vezes por segundo, então não pude
usar `input()` nem laços que travassem a janela. Também precisei garantir
que o jogo não quebrasse com **entradas inválidas** (clique fora dos botões,
letra repetida, tecla que não é letra) nem com problemas no **arquivo de
histórico** (arquivo inexistente ou linha corrompida). Também foi preciso
animar o boneco e as estrelas sem travar a janela. Por fim, ajustar o layout
para o boneco, o balão de fala e o painel de resultado conviverem sem
sobreposição exigiu várias rodadas de teste visual.

### Pergunta 3 — Como você contribuiu para resolver essa dificuldade?

Organizei o código em funções pequenas e com responsabilidade única, o que
permitiu testar a lógica **sem abrir a janela** (usando o driver `dummy` do
SDL). Criei um script de testes que simula cliques e teclas e verifica
vitória, derrota, letra repetida, clique inválido e leitura/escrita do
arquivo. Para o visual, gerei capturas de tela de cada estado e revisei
posições e tamanhos de fonte. No arquivo, usei `try/except` e ignorei linhas
inválidas, garantindo que o jogo continue funcionando mesmo com dados
corrompidos. Desenvolvi o projeto sozinho, mas revisei todo o código para
conseguir explicá-lo na defesa individual.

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
| Mudar o limite de erros de um nível | `DIFICULDADES["MEDIO"]["max_erros"]` |
| Mudar o tamanho das palavras de um nível | `min_letras` e `max_letras` em `DIFICULDADES` |
| Mudar a dificuldade inicial | `DIFICULDADE_ATUAL = "MEDIO"` |
| Mudar a dica de uma categoria | `DICAS_CATEGORIA["Tecnologia"]` |
| Mudar quando a dica é revelada | `ERROS_PARA_REVELAR = 3` |
| Mudar o número de tentativas do modo sem nível | `MAX_ERROS = 6` |
| Mudar a pontuação por acerto | `PONTOS_POR_ACERTO = 10` |
| Mudar o bônus de vitória | `BONUS_POR_ERRO_RESTANTE = 5` |
| Acrescentar uma palavra | adicionar um dicionário na lista `PALAVRAS` |
| Mostrar mais partidas no histórico | `LIMITE_HISTORICO = 8` |

## Checklist antes da entrega

- [ ] O jogo abre e funciona sem erros.
- [ ] O menu e as instruções estão claros.
- [ ] As regras e os objetivos estão definidos.
- [ ] Todos os conteúdos obrigatórios foram utilizados.
- [ ] O `historico.txt` é criado e consultado corretamente.
- [ ] Testei o jogo em todas as telas.
- [ ] Testei os três níveis (Fácil, Médio e Difícil).
- [ ] As animações e o tema não atrapalham a leitura.
- [ ] Todos conseguem explicar o funcionamento do código.
- [ ] Código-fonte e arquivos estão organizados para entrega.
