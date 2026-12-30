# Jeep cortando a 4.000 giros (P1400)

Projeto para descobrir por que um Jeep 2.0 turbo, 2018/19, corta o giro perto de 4.000 rpm com o código P1400 e sem luz no painel.

**Situação em 29/12/2026:** passo 3 de 6. A central foi identificada, e falta gravar os dados do carro até o corte.

## Comece por aqui

| Você quer | Vá para |
| --- | --- |
| **Entender tudo em 5 minutos, com imagens** | [apresentacao/](apresentacao/README.md) |
| Ver os fatos, os suspeitos e o plano | [docs/caso.md](docs/caso.md) |
| **Gravar os dados pelo celular, passo a passo** | [docs/androbd.md](docs/androbd.md) |
| Montar o PC com Omarchy | [docs/omarchy.md](docs/omarchy.md) |
| Ver qual é a central e quem consegue gravá-la | [docs/central.md](docs/central.md) |
| Mandar uma gravação do carro | [dados/README.md](dados/README.md) |
| Conversar e ver o que falta | [Issues](https://github.com/pierrebaga123/jeep-p1400/issues) |

## Rodar no PC

```bash
git clone https://github.com/pierrebaga123/jeep-p1400
cd jeep-p1400
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
claude
```

O Claude Code lê o `CLAUDE.md` sozinho. Um bom primeiro pedido: *"Leia o caso, veja as issues abertas e me diga o que eu faço agora"*.

## Scripts

| Comando | O que faz |
| --- | --- |
| `python scripts/gravar.py --info` | Lê códigos, número da calibração e CVN |
| `python scripts/gravar.py` | Grava os dados do carro em CSV |
| `python scripts/analisar.py dados/ARQUIVO.csv` | Acha os cortes, desenha os gráficos e mostra o que mudou primeiro |

Os dois só leem. Nada aqui grava na central. O analisador foi testado com dados simulados, e o gravador, com um adaptador simulado. **Nenhum foi testado neste carro ainda.**

## Como a gente conversa

- Cada passo pendente é uma **issue**. Comente nela o que fez, o que viu e as fotos.
- Terminou? Feche a issue com uma linha de resultado.
- Este repositório é **público**: não poste chassi, placa, número de série da central, endereço nem telefone.

Para quem só quer o guia, sem programar: baixe o `index.html` e abra no navegador.
