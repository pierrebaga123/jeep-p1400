# Projeto: Jeep com corte a 4.000 giros (P1400)

Contexto passado de uma conversa no Claude em 29/12/2026. Responda em português do Brasil, em linguagem simples.

## O carro

- Jeep, 4 cilindros, gasolina, ano 2018 ou 2019 (informado pelo dono)
- Modelo deduzido: Wrangler JL 2.0 turbo. **Falta confirmar no documento ou pelo chassi.**
- Quilometragem: não informada

## O problema

- Código: P1400
- Sintoma: corta o giro acima de 4.000 rpm, com o carro andando
- Painel: nenhuma luz acesa
- O dono tem quase certeza de que o mapa da central foi modificado
- Não se sabe quem fez o remap nem se há módulo de potência instalado

## O que já foi concluído

- Nesse Jeep, P1400 indica calibração não original na central do motor. Alguns sites genéricos falam em EGR, mas essa definição não parece ser a deste carro.
- O P1400 torna o remap muito provável, mas **não prova** que o corte venha dele.
- O P1400 pode continuar gravado mesmo depois de voltar ao original. O resultado se mede pelo corte, não pelo código.
- Há relato de concessionária que se recusou a regravar por causa desse código.

### Suspeitos, em ordem

1. Mapa ruim ou com limite de giro alterado
2. Pressão do turbo errada (wastegate, válvula de alívio, mangueira)
3. Velas ou bobinas falhando sob carga
4. Falta de pressão de combustível em giro alto

## Plano

- [ ] 1. Não passar de 4.000 giros até resolver, fora o teste curto do passo 3. Parar se a luz da injeção piscar ou a temperatura subir.
- [ ] 2. Perguntar ao dono anterior ou a quem fez o remap pelo arquivo original. Procurar módulo de potência ligado aos sensores; se houver, retirar e testar.
- [ ] 3. Gravar dados com AndrOBD e adaptador ELM327 num trecho curto até o corte, em local seguro, com um passageiro no celular. Exportar em CSV.
- [ ] 4. Ver o que muda primeiro na hora do corte (tabela abaixo).
- [ ] 5. Se apontar para o mapa: oficina com wiTECH 2.0 confere o CVN, salva o que está gravado e regrava pelo chassi, com fonte estabilizada na bateria.
- [ ] 6. Repetir a gravação e comparar com a do passo 3.

### Como ler os dados

| O que acontece no corte | Pista principal |
| --- | --- |
| Nada cai e corta sempre no mesmo giro | Limite no mapa |
| Pressão do turbo cai | Mangueiras, wastegate, válvula de alívio |
| Pressão de combustível cai | Bomba ou alimentação |
| Motor treme ou falha | Velas ou bobinas |
| Borboleta fecha com o pé embaixo | Central se protegendo; fazer scanner completo |

Dados a gravar, se a central liberar: giro, pressão no coletor, borboleta, avanço de ignição, pressão de combustível.

## Ferramentas

**Leitura (pode usar):**

- AndrOBD, aplicativo Android aberto e gratuito: https://github.com/fr3ts0n/AndrOBD
- WiCAN, adaptador OBD com ESP32 e firmware aberto: https://github.com/meatpiHQ/wican-fw
- Sem bypass do gateway de segurança, a tomada OBD desse Jeep só permite leitura

**Gravação do mapa:**

- Caminho principal: wiTECH 2.0, que baixa o arquivo oficial. Exige assinaturas e um crédito por chassi. Preço e regras no Brasil não foram confirmados.
- Alternativa: especialista em remap com ferramenta que atenda a central. bFlash e Flex listam o Wrangler ou a GPEC4. Confirmar pelo número da central.
- Código aberto: nada pronto foi encontrado para essa central.
  - OpenGPEC: em fase de pesquisa, mira a GPEC2: https://github.com/NLValero/OpenGPEC
  - Flashy: voltado para centrais GM: https://kidturbo.github.io/Flashy/Read-Write-Instructions.html

## Regras para o Claude neste projeto

- ESP32, Arduino e scripts servem só para **ler e analisar**. Não gravar a central do carro com eles.
- Não usar "mapa original" baixado de fórum, aparelho clonado nem wiTECH pirata.
- Não enviar comandos na rede CAN com o carro andando.
- Não sugerir compra de peça antes de ver os dados do passo 3.
- Separar sempre o que foi medido do que é hipótese.

## Primeira tarefa

Quando o CSV do AndrOBD estiver nesta pasta, criar um script em Python que:

1. Identifique as colunas de giro, pressão no coletor, borboleta, avanço e pressão de combustível
2. Encontre os momentos de corte perto de 4.000 rpm
3. Mostre em gráfico os 5 segundos antes e depois de cada corte
4. Diga qual sinal mudou primeiro e compare com a tabela acima

## Mensagem para a oficina

> Tenho um Jeep Wrangler 2.0 turbo, 2018/19, com P1400 e suspeita de remap. Ele corta a 4.000 giros andando, sem luz no painel. Vocês conferem o CVN e regravam a central do motor com o arquivo de fábrica pelo chassi, mesmo com esse código? Quanto custa e vocês salvam o mapa atual antes?

## Fontes

- P1400 em Wrangler 2.0 turbo: https://www.jlwranglerforums.com/forum/threads/wrangler-hurricane-turbo-engine-flash-tune.2186/page-2
- P1400 após voltar ao original e recusa da concessionária: https://www.jlwranglerforums.com/forum/threads/dealer-wont-reflash-or-do-anything-bc-of-p1400-code-updated-with-codes-for-those-asking.117062/
- Manual J2534 da FCA (wiTECH e assinaturas): https://kb.fcawitech.com/assets/FCA%20US%20LLC%20J2534%20Manual.pdf
- bFlash, centrais atendidas: https://bflash.eu/news/bflash-update-v2402a
- Flex, centrais atendidas: https://magicmotorsport.us/flex-obd-solution-for-continental-gpecx/
- Rede CAN do Wrangler JL: https://www.jlwranglerforums.com/forum/threads/jeep-hacking-can-c-can-ihs-uds-reverse-engineering.82139/
