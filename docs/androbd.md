# Gravar os dados com o AndrOBD

Tutorial para o celular Android. Os nomes dos botões vieram do código do aplicativo em português; na sua versão, podem mudar um pouco.

![Quatro telas: ligar o envio, marcar os sinais, deixar o gráfico aberto e mandar o arquivo](img/androbd-gravar.png)

## Antes de tudo, uma vez só

1. Abra o AndrOBD, toque no menu **⋮** e entre em **Configurações**.
2. Ligue **manter tela principal ligada**.
3. Entre em **Opções de exportação de CSV** e ligue **Enviar depois de exportar**. Ela vem desligada. Sem ela, o arquivo é salvo numa pasta escondida e nada aparece para enviar.

## Parte 1: conectar

1. Encaixe o ELM327 na tomada embaixo do volante, com o carro desligado.
2. Ligue só a ignição, sem dar partida.
3. No Bluetooth do celular, pareie o adaptador. A senha costuma ser `1234` ou `0000`.
4. No AndrOBD, toque em **Conectar** e escolha o adaptador na lista.
5. Toque em **Serviços OBD** e depois em **Dados OBD**. Deve aparecer uma lista com números.

## Parte 2: temperaturas com o motor frio

Faça antes da primeira partida do dia, depois de uma noite parado.

1. Na lista, procure:
   - **Temperatura do Líquido de Arrefecimento** (é a da água)
   - **Temperatura do óleo do motor**
   - **Temperatura do Ar de Admissão**
2. Espere uns 20 segundos, porque o aplicativo atualiza essas três só a cada 10 segundos.
3. Tire um print da tela.

As três devem estar parecidas. Uma muito diferente, ou perto de -40 °C, aponta para sensor ou fio. Se a do óleo não aparecer, a central não libera essa leitura por ali.

## Parte 3: gravar o corte

1. Ligue o motor e deixe chegar à temperatura normal.
2. Em **Dados OBD**, **segure o dedo** em **RPM do Motor** até marcar. Depois toque nos outros:

| Marque | Como aparece na lista |
| --- | --- |
| Giro | RPM do Motor |
| Pressão no coletor | Pressão do Tubo Distribuidor de Admissão |
| Borboleta | Posição do Acelerador, ou *Absolute Throttle Position* |
| Pedal | Posição Absoluta do Pedal do Acelerador D |
| Avanço | Avanço de Tempo (Cil. #1) |
| Combustível | Pressão da Linha de Combustível, ou *Fuel Pressure (gauge)* |
| Água | Temperatura do Líquido de Arrefecimento |
| Óleo | Temperatura do óleo do motor |

3. Toque no ícone de **Gráfico**, no alto da tela. A partir daí, o aplicativo lê só o que você marcou, e a gravação fica mais rápida.
4. **Deixe o gráfico aberto** e entregue o celular para outra pessoa.
5. Em rua vazia, com o câmbio no manual em 2ª, acelere firme até cortar e solte. Faça três vezes.
6. **Pare na hora** se a luz da injeção piscar, a temperatura subir ou a luz do óleo acender.

## Parte 4: mandar o arquivo

1. Estacione. Sem sair do gráfico, toque em **compartilhar**.
2. Escolha o Claude e mande na conversa do Jeep. Se ele não aparecer, salve no Drive e anexe depois.
3. Por garantia, volte uma vez e toque em **Salvar medição**.

## Não toque

- **Limpar código de falhas:** apaga as pistas que estamos procurando.
- **Controle de teste OBD:** pode acionar partes do carro.
- **Sair de Dados OBD antes de enviar:** [trocar de função apaga a gravação](https://github.com/fr3ts0n/AndrOBD/wiki/Data-recording).

Não publique o print de **OBD Informações do Veículo**, porque ele mostra o chassi.

## Se der problema

| O que acontece | O que fazer |
| --- | --- |
| O adaptador não aparece na lista | Pareie primeiro no Bluetooth do celular |
| Conecta e não mostra dados | Confira se a ignição está ligada |
| Adaptador só BLE | Configurações, Opções de OBD, Tipo de adaptador: escolha BLE |
| Toquei em compartilhar e não abriu nada | Ligue **Enviar depois de exportar** e toque de novo |
| Um sinal da tabela não existe | A central não libera. Grave os outros |

Fonte: [código do AndrOBD](https://github.com/fr3ts0n/AndrOBD), consultado em 29/12/2026. Ainda não testamos este passo a passo no carro.
