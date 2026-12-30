# A central

| Item | Valor |
| --- | --- |
| Número da peça | `05150861AH` |
| Fabricante | Continental, etiqueta Mopar |
| Código Continental | `A2C7529110600` |
| Família | Deve ser GPEC4. Confirmar com a ferramenta de leitura |
| Atende | [Jeep 2.0 turbo de 2018 em diante](https://www.moparpartsgiant.com/parts/mopar-module-engine-controller~5150861ah.html): Wrangler e Cherokee |
| Substituída por | [`05150861AI` e `05150861AJ`](https://store.mopar.com/oem-parts/mopar-engine-controller-module-5150861aj) |

O número de série existe, mas não entra aqui porque identifica o módulo do dono.

## O que olhar nela

- **Emenda da tampa:** cola nova, riscos ou marca de chave indicam que ela já foi aberta.
- **Conectores:** umidade, pino torto ou crosta verde ou branca. Só mexer com a ignição desligada e a bateria desconectada.

A etiqueta não mostra se houve remap, porque o programa fica dentro.

## Calibração e CVN

`python scripts/gravar.py --info` pede à central o número da calibração e o CVN, uma soma que identifica o programa. Anote os dois na issue. A oficina compara com os de fábrica.

- **CVN diferente do de fábrica:** o programa foi alterado ou é outra versão.
- **CVN igual não garante** que o mapa é original, porque [ferramentas de remap conseguem corrigir esse número](https://ecutools.vn/en/continental-gpec2a-module/).

## Quem consegue regravar

| Caminho | O que é | Observação |
| --- | --- | --- |
| wiTECH 2.0 | Sistema oficial. Baixa o arquivo pelo chassi | Primeira opção. [Exige assinaturas e crédito por veículo](https://kb.fcawitech.com/assets/FCA%20US%20LLC%20J2534%20Manual.pdf) |
| bFlash | Ferramenta de especialista | [Lista o Wrangler 2.0T em modo boot](https://bflash.eu/news/bflash-update-v2402a) |
| Flex | Ferramenta de especialista | [Lista a GPEC4](https://magicmotorsport.us/flex-obd-solution-for-continental-gpecx/) |

Código aberto que grave essa central: nenhum encontrado até 29/12/2026. O [OpenGPEC](https://github.com/NLValero/OpenGPEC) ainda é pesquisa e mira outra família, a GPEC2.

Antes de qualquer gravação: salvar o que está no carro hoje e ligar a bateria a uma fonte estabilizada.

## Mensagem para a oficina

> Tenho um Jeep 2.0 turbo, 2018/19, com P1400 e suspeita de remap. Ele corta a 4.000 giros andando, sem luz no painel. A central é a Continental 05150861AH. Vocês conferem o CVN, salvam o mapa atual e regravam o arquivo de fábrica pelo chassi, mesmo com esse código? Quanto custa?
