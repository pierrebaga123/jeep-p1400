# Montar o PC com Omarchy

## Programas recomendados

| Para quê | Programa | Roda no Omarchy? |
| --- | --- | --- |
| Conversar com o projeto | Claude Code | Sim, [já vem com o Omarchy](https://learn.omacom.io/2/the-omarchy-manual) |
| Gravar dados do carro | `scripts/gravar.py`, com [python-OBD](https://github.com/brendan-w/python-OBD) | Sim |
| Achar o corte e ver gráficos | `scripts/analisar.py` | Sim |
| Gravar pelo celular | [AndrOBD](https://github.com/fr3ts0n/AndrOBD) | É do Android. O CSV dele abre no `analisar.py` |
| Ver a rede CAN crua (opcional) | [SavvyCAN](https://aur.archlinux.org/pkgbase/savvycan/), pelo AUR | Sim, mas precisa de um adaptador CAN, como o [WiCAN](https://github.com/meatpiHQ/wican-fw). O ELM327 não serve |
| Diagnóstico oficial wiTECH 2.0 | Site da Stellantis com o aparelho MDP | [Funciona no navegador](https://kb.fcawitech.com/print-87.html), e o [Chrome é aceito](https://kb.fcawitech.com/pdf-1005.html). Precisa do aparelho e das assinaturas |
| Regravar com wiTECH por J2534 | Aplicativo J2534 da Stellantis | **Não.** [Pede Windows 10 ou 11](https://kb.fcawitech.com/article/witech-2-0-j2534-pc-requirements-920.html) |

Não grave a central por máquina virtual nem por Wine. Se o USB cair no meio, a central pode parar de funcionar.

## Instalar

```bash
sudo pacman -S --needed git python
git clone https://github.com/pierrebaga123/jeep-p1400
cd jeep-p1400
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Se o `pip` reclamar da versão do Python, peça ao Claude para criar o ambiente com Python 3.13 pelo `mise`. O python-OBD também existe [no AUR](https://aur.archlinux.org/packages/python-obd).

## Adaptador ELM327

**USB é o mais simples no PC.**

```bash
sudo usermod -aG uucp $USER    # uma vez; depois saia da sessão e entre de novo
ls /dev/ttyUSB*
python scripts/gravar.py --info --porta /dev/ttyUSB0
```

**Bluetooth clássico** precisa do `rfcomm`, que no Arch fica no pacote [bluez-deprecated-tools](https://www.archlinux.org/packages/extra/x86_64/bluez-deprecated-tools):

```bash
sudo pacman -S --needed bluez-deprecated-tools
bluetoothctl                   # scan on, pair MAC, trust MAC, quit
sudo rfcomm bind 0 MAC 1       # troque MAC pelo endereço do adaptador
python scripts/gravar.py --info --porta /dev/rfcomm0
```

A senha do pareamento costuma ser `1234` ou `0000`. Adaptador só BLE não cria `/dev/rfcomm0`: nesse caso, grave pelo celular.

## Usar

1. Ignição ligada, adaptador na tomada OBD.
2. `python scripts/gravar.py --info` e anote o resultado na issue.
3. `python scripts/gravar.py` e faça o teste descrito em [caso.md](caso.md). Ctrl+C no fim.
4. `python scripts/analisar.py dados/ARQUIVO.csv`
5. Abra os gráficos em `resultados/` e confira se batem com o que você sentiu dirigindo.

Se o gravador mostrar menos de duas linhas por segundo, tire sinais da lista `RAPIDOS` no `gravar.py`. Com leitura lenta, não dá para saber o que mudou primeiro.
