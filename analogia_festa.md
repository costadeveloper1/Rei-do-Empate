# 🎉 Analogia da Festa — Sistema analises de Empates
Essa analogia é porque eu não sou programador e preciso de explicações do que estamos trabalhando e o que você está alterando. 


## IMPORTANTE##
  **Mostrar explicações**
   - Todas as vezes que for fazer alguma alteração coloque uma explicação o mais detalhada possivel.
   - Apresente os prós e contras dessa alteração.
  **Mostrar explicações**
   - Manter focado no que estamos alterando, para não alterar coisas que já estão funcionado bem no projeto.


## Personagens e Funções

- **MC (Mestre de Cerimônias) — Você:**  
  É quem comanda a festa. Decide qual mesa (mercado) vai usar para fazer apostas, escolhendo entre as 6 mesas disponíveis na festa.

- **Festa dos Mercados:**  
  É o aplicativo completo, com 6 salões diferentes onde acontecem as apostas.

- **Salões (Mercados):**  
  São os 6 tipos diferentes de apostas disponíveis:
  - **Salão Asiáticos HT** (verde) - Regras especiais com multiplicadores fixos
  - **Salão Asiáticos FT** (azul) - Regras especiais com multiplicadores fixos  
  - **Salão Casa +4** (laranja) - Regras flexíveis com fórmula matemática
  - **Salão Casa +6** (Marron) - Regras flexíveis com fórmula matemática
  - **Salão +1** (roxo) - Regras flexíveis com fórmula matemática
  - **Salão Fora +4** (vermelho) - Regras flexíveis com fórmula matemática

- **Mesas (Sequências de Apostas):**  
  Dentro de cada salão, são as sequências ativas de apostas. Cada mesa representa uma sequência que pode ter múltiplos jogos até dar GREEN ou ser abandonada.

- **Convidados (Jogos):**  
  São os jogos de futebol disponíveis para apostas, vindos da página Home. Cada convidado pode sentar em qualquer mesa (mercado), mas nunca duas vezes na mesma mesa.

- **Garçom (Modal):**  
  É a janela que aparece quando você clica em um salão. Ele te ajuda a escolher o próximo jogo, anotar a ODD e o valor da aposta.

- **Cardápio (Lista de Jogos):**  
  É a lista de todos os jogos disponíveis que o garçom te mostra para escolher.

- **Pedidos (Apostas):**  
  São as apostas individuais que você faz em cada jogo. Cada pedido tem: jogo escolhido, ODD e valor apostado.

- **Cozinheiros (Lógica de Cálculo):**  
  Cada salão tem seus próprios cozinheiros com receitas diferentes:
  - **Cozinheiros Asiáticos:** Usam multiplicadores fixos (x3, x3, x3, x2.5, x2.2...)
  - **Cozinheiros Casa/Fora:** Usam fórmula matemática `Stake = Soma / (Odd - 1.25)`

- **Botões de Ação:**
  - **Botão GREEN (Verde Escuro):** Como pagar a conta e sair da mesa com lucro
  - **Botão RED (Vermelho Escuro):** Como continuar na mesa e fazer outro pedido
  - **Botão ABANDONAR (Amarelo):** Como sair da mesa com prejuízo

---

## Fluxo da Festa (Sistema de Apostas Martingale)

1. **Você chega na festa e vê os 6 salões (mercados) disponíveis.**
   - Cada salão tem sua cor específica e regras próprias
   - Alguns salões têm mesas vazias, outros têm sequências ativas

2. **Você escolhe um salão clicando no card do mercado.**
   - O garçom (modal) aparece imediatamente
   - Ele te mostra o cardápio (lista de jogos) da página Home

3. **Para uma nova sequência:**
   - Você escolhe um jogo do cardápio
   - Anota a ODD (preço do prato)
   - Anota o valor inicial da aposta
   - Clica em "Iniciar Sequência"

4. **Para uma sequência ativa:**
   - Você vê as sequências ativas na mesa
   - Escolhe qual sequência quer continuar
   - Seleciona o próximo jogo do cardápio
   - Anota a ODD e o valor sugerido (ou edita se quiser)
   - Clica em GREEN/RED/ABANDONAR

5. **O cozinheiro (lógica de cálculo) processa seu pedido:**
   - **Salões Asiáticos:** Aplica multiplicadores fixos automaticamente
   - **Salões Casa/Fora:** Calcula valor sugerido com a fórmula matemática
   - Você pode aceitar o valor sugerido ou editar

6. **Após o resultado do jogo:**
   - **GREEN:** Finaliza a sequência com lucro, mesa fica livre
   - **RED:** Adiciona valor perdido à sequência, calcula próximo valor
   - **ABANDONAR:** Finaliza sequência com prejuízo, mesa fica livre

7. **O visual do salão (card) se atualiza:**
   - Mostra quantas sequências ativas existem
   - Exibe valores acumulados em vermelho (perdidos)
   - Exibe próximo valor sugerido em verde

---

## Regras Especiais da Festa

### **Regra do Convidado Único:**
- Cada jogo só pode sentar uma vez em cada mesa (mercado)
- Mas pode sentar em mesas diferentes (mercados diferentes)
- Exemplo: Palmeiras x Flamengo pode apostar em Asiáticos HT + Casa +4 + +1

### **Regra das Sequências:**
- Uma sequência pode ter múltiplos jogos
- Continua até dar GREEN ou ser abandonada
- Cada sequência tem ID único para identificação

### **Regra dos Cozinheiros:**
- **Cozinheiros Asiáticos:** Menu fixo com preços predefinidos
- **Cozinheiros Casa/Fora:** Preço depende do que você pediu antes

### **Regra dos Garçons:**
- Sempre mostram o cardápio atualizado (jogos da Home)
- Anotam exatamente o que você pedir (ODD e valor)
- Não interferem nas decisões, só anotam

---

## Resumindo

- **Você (MC) tem controle total sobre qual mesa usar e quando.**
- **Cada salão (mercado) tem suas próprias regras e cozinheiros.**
- **O garçom (modal) te ajuda a fazer pedidos mas não decide por você.**
- **As sequências continuam até você decidir parar (GREEN/ABANDONAR).**
- **O visual dos salões (cards) mostra sempre o estado atual das mesas.**
- **Cada jogo pode participar de múltiplos mercados, mas nunca duas vezes no mesmo.** 