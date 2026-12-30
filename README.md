# Jeep cortando a 4.000 giros (P1400)

Guia em português para diagnosticar um Jeep 4 cilindros a gasolina, 2018/19, que corta o giro acima de 4.000 rpm com o código P1400 e sem luz no painel.

**Suspeita principal:** mapa modificado na central do motor. O P1400 indica calibração que não é a de fábrica, mas não prova que o corte venha dela.

## O que tem aqui

| Arquivo | Para que serve |
| --- | --- |
| `index.html` | Página interativa: passos para marcar, causa provável e mensagem para a oficina. Baixe e abra no navegador. |
| `CLAUDE.md` | Contexto completo do caso, para continuar no Claude Code. |

## Passo a passo

1. Não passe de 4.000 giros até resolver, fora o teste curto do passo 3.
2. Procure o arquivo original do mapa e veja se há módulo de potência instalado.
3. Grave os dados até o corte com [AndrOBD](https://github.com/fr3ts0n/AndrOBD) e um adaptador ELM327. Faça em local seguro, com um passageiro no celular.
4. Veja qual sinal muda primeiro.
5. Se for o mapa, regrave o arquivo de fábrica pelo chassi numa oficina com wiTECH 2.0. Se for peça, conserte a peça.
6. Repita a gravação e compare.

## Como ler o corte

| O que acontece | Pista principal |
| --- | --- |
| Nada cai e corta sempre no mesmo giro | Limite no mapa |
| Pressão do turbo cai | Mangueiras, wastegate ou válvula de alívio |
| Pressão de combustível cai | Bomba ou alimentação |
| Motor treme ou falha | Velas ou bobinas |
| Borboleta fecha com o pé embaixo | Central se protegendo; fazer scanner completo |

## Avisos

- Não há arquivo de mapa neste repositório. Não grave a central com ESP32, Arduino ou "mapa original" baixado da internet.
- O modelo (Wrangler 2.0 turbo) foi deduzido pela descrição e precisa ser confirmado.
- Nada foi medido no carro ainda. O diagnóstico final é do mecânico.

Feito com o Claude, a partir do relato do dono e de fontes públicas.
