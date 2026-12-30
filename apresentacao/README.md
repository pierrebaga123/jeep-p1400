# Apresentação: o Jeep que para nos 4.000 giros

Para quem chegou agora e precisa entender a situação. São 10 slides, com a explicação embaixo de cada um. **Retrato de 29/12/2026:** o estado atual fica em [docs/caso.md](../docs/caso.md) e nas [issues](https://github.com/pierrebaga123/jeep-p1400/issues).

- [Baixar em PDF](jeep-apresentacao.pdf)
- [Texto corrido, para ler em voz alta](narracao.txt)

## 1. O Jeep que para nos 4.000 giros

![Slide 1: O Jeep que para nos 4.000 giros](01-capa.png)

Este é um resumo para quem chegou agora. É a história de um Jeep 2.0 turbo que anda bem, mas não passa de 4.000 giros. Vamos ver o que está acontecendo, o que já se sabe e o que falta fazer.

## 2. O carro anda bem até 4.000 giros e depois corta

![Slide 2: O carro anda bem até 4.000 giros e depois corta](02-problema.png)

Abaixo de 4.000 giros, o carro anda normal. Quando passa disso, com o carro andando, o motor corta e não sobe mais. Nenhuma luz acende no painel. No scanner aparece um código só: P1400.

## 3. O código P1400 aponta para um programa alterado

![Slide 3: O código P1400 aponta para um programa alterado](03-codigo.png)

A central é o computador do motor, e o mapa é o programa que roda dentro dela. Nesse Jeep, o P1400 avisa que esse programa não é o de fábrica. O dono tem quase certeza de que fizeram um remap. Mas atenção: o código não prova que o corte vem daí.

## 4. A etiqueta confirmou qual é a central

![Slide 4: A etiqueta confirmou qual é a central](04-central.jpg)

A foto da etiqueta resolveu uma dúvida importante. A peça é a Continental 05150861AH, do Jeep 2.0 turbo. Nada nela indica versão especial. Há manchas de ferrugem em volta, então vale olhar os conectores.

## 5. Há seis suspeitos, e nenhum foi medido ainda

![Slide 5: Há seis suspeitos, e nenhum foi medido ainda](05-suspeitos.png)

Os suspeitos são: temperatura da água ou do óleo, mapa modificado, pressão do turbo, vela ou bobina, combustível e mau contato. Tudo isso é suspeita. Por isso o combinado é não comprar peça nem regravar nada antes de medir.

## 6. A temperatura é a primeira coisa a olhar

![Slide 6: A temperatura é a primeira coisa a olhar](06-temperatura.png)

Se a central acha que o motor está quente demais, ela pode segurar o giro para proteger. Isso pode acontecer mesmo com o motor bom, se um sensor estiver mentindo. O teste é fácil: depois de uma noite parado, água, óleo e ar devem marcar quase a mesma temperatura. Se um fugir muito, achamos uma pista.

## 7. O teste grava o que o motor faz até o corte

![Slide 7: O teste grava o que o motor faz até o corte](07-teste.png)

Um adaptador chamado ELM327 vai na tomada embaixo do volante. Ele manda os dados para o celular, e o aplicativo AndrOBD grava. Depois, com o motor quente e a rua vazia, o dono acelera até cortar, três vezes, com outra pessoa segurando o celular. Se acender luz ou esquentar, para na hora.

## 8. O primeiro sinal que cai mostra a pista

![Slide 8: O primeiro sinal que cai mostra a pista](08-leitura.png)

Na gravação, a pergunta é: o que mudou primeiro? Se a pressão do turbo cai antes, a pista é o turbo. Se cai o combustível, é a alimentação. Se nada cai, sobra o limite no mapa ou a proteção por temperatura. O gráfico do slide é um exemplo simulado, não é medição deste carro.

## 9. Estamos no passo 3 de 6

![Slide 9: Estamos no passo 3 de 6](09-passos.png)

Já foi feito: identificar a central, instalar o aplicativo e organizar o projeto. Agora falta gravar os dados. Depois vem achar a causa, consertar e testar de novo. Está resolvido quando o carro passar liso dos 4.000 giros.

## 10. Próximo passo: 30/12, às 8h30, com o motor frio

![Slide 10: Próximo passo: 30/12, às 8h30, com o motor frio](10-proximo.png)

Primeiro, encaixar o ELM327 com o carro desligado. Depois, ligar só a ignição, sem dar partida, e anotar a temperatura da água, do óleo e do ar. Por fim, ligar o motor, ver o giro mexer no celular e tirar uma foto da tela. O dono cuida dos testes no carro, e o colega analisa no PC com o Claude dele.
