# O caso

## Confirmado

| Item | Valor | Como se sabe |
| --- | --- | --- |
| Motor | 2.0 turbo, 4 cilindros, gasolina | Número da central |
| Central | Continental `05150861AH` | Foto da etiqueta |
| Código | P1400 | Lido pelo dono |
| Sintoma | Corta o giro acima de 4.000 rpm, andando | Relato do dono |
| Painel | Nenhuma luz acesa | Relato do dono |

## Falta confirmar

- Modelo: deve ser Wrangler. A mesma central também sai no Cherokee.
- Ano exato: 2018 ou 2019.
- Se houve remap, quem fez e se existe o arquivo original. O dono tem quase certeza de que o mapa foi modificado.
- Se há módulo de potência ligado aos sensores.
- Quilometragem.

## O que o P1400 diz

Nesse Jeep, o P1400 acusa [calibração que não é a de fábrica](https://www.jlwranglerforums.com/forum/threads/wrangler-hurricane-turbo-engine-flash-tune.2186/page-2). Alguns sites genéricos falam em EGR, mas essa definição não parece ser a deste carro.

- Ele não prova que o corte venha do mapa. [Um técnico relatou](https://diag.net/msg/m37fjavh6wfgmimxs7t0dx79ae) um Wrangler 2.0 com P1400 depois de uma atualização que falhou, e o carro andava bem.
- Ele [pode continuar gravado](https://www.jlwranglerforums.com/forum/threads/dealer-wont-reflash-or-do-anything-bc-of-p1400-code-updated-with-codes-for-those-asking.117062/) mesmo com tudo original. O resultado se mede pelo corte.

## Suspeitos, em ordem

1. Mapa ruim ou com limite de giro alterado
2. Proteção por temperatura da água ou do óleo. [As centrais GPEC4 têm limitadores de giro ligados às duas](https://bitsoftware.com/bitedit/catalog/102)
3. Pressão do turbo errada: wastegate, válvula de alívio ou mangueira
4. Velas ou bobinas falhando sob carga
5. Falta de pressão de combustível em giro alto
6. Mau contato nos conectores da central. A foto mostra manchas de ferrugem em volta

## Olhar primeiro: temperatura da água e do óleo

O dono acha que esta pode ser a causa real. **É hipótese: nada foi medido ainda.** Se a central enxergar água ou óleo quente demais, ela pode limitar o giro para proteger o motor, mesmo que o defeito seja só do sensor.

**Teste com o motor frio**, depois de uma noite parado, com a ignição ligada e o motor desligado:

- [ ] Anotar a temperatura da água, do óleo e do ar de admissão
- [ ] As três devem estar próximas entre si e perto da temperatura do dia
- [ ] Uma muito diferente das outras, ou perto de -40 °C, aponta para sensor, conector ou fio

**Depois, no teste do corte**, anotar as duas temperaturas no momento em que o giro corta. Se a central não liberar a do óleo, pedir essa leitura na oficina.

## Plano

- [ ] **1. Poupar o motor.** Não passar de 4.000 giros, fora o teste do passo 3. Vale até o fim.
- [ ] **2. Procurar a modificação.** Arquivo original, módulo de potência, tampa da central aberta.
- [ ] **3. Gravar os dados até o corte.** ← *estamos aqui*
- [ ] **4. Ver o que muda primeiro.**
- [ ] **5. Consertar o que os dados mostrarem.** Mapa: regravar o original em oficina com wiTECH. Peça: consertar a peça.
- [ ] **6. Repetir a gravação e comparar.**

## Como fazer o teste do passo 3

1. Motor na temperatura normal, em lugar seguro e sem trânsito. Quem dirige não mexe no PC nem no celular.
2. Câmbio no modo manual, em 2ª marcha. Assim a troca de marcha não se confunde com o corte.
3. Acelerar firme até cortar, aliviar logo e deixar o motor respirar. Fazer três vezes.
4. **Parar na hora** se a luz da injeção piscar, a temperatura subir ou a luz do óleo acender.

Sinais a gravar: giro, pressão no coletor, borboleta, pedal, avanço, pressão de combustível, velocidade e temperaturas da água e do óleo. Só aparece o que a central liberar.

A pressão no coletor pela leitura padrão [vai só até 255 kPa](https://www.wikipedia.org/wiki/OBD-II_PIDs). Se bater nesse valor, a pressão real pode ser maior.

## Como ler o corte

| O que acontece | Pista principal |
| --- | --- |
| Nada cai e corta sempre no mesmo giro | Limite no mapa ou proteção por temperatura |
| Pressão do turbo cai | Mangueiras, wastegate ou válvula de alívio |
| Pressão de combustível cai | Bomba ou alimentação |
| Motor treme ou falha | Velas ou bobinas |
| Borboleta fecha com o pé embaixo | Central se protegendo: scanner completo |
| Água ou óleo muito quente, ou leitura absurda | Arrefecimento, óleo ou sensor |

## Histórico

- **29/12/2026:** caso aberto, central identificada pela etiqueta, AndrOBD instalado no celular do dono. O dono pediu atenção especial à temperatura da água e do óleo.
