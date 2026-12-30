#!/usr/bin/env python3
"""Grava os dados do Jeep em CSV por um adaptador ELM327. Só lê, nunca escreve no carro.

  python scripts/gravar.py                      procura o adaptador sozinho
  python scripts/gravar.py --porta /dev/ttyUSB0
  python scripts/gravar.py --info               lê códigos, calibração e CVN, sem gravar

Pare com Ctrl+C. O arquivo vai para dados/. O chassi não é lido nem gravado.
"""
import argparse
import csv
import sys
import time
from datetime import datetime
from pathlib import Path

# Lidos em toda volta. Quanto menos sinais aqui, mais leituras por segundo.
RAPIDOS = [
    ("giro_rpm", "RPM"),
    ("pressao_coletor_kpa", "INTAKE_PRESSURE"),
    ("borboleta_pct", "THROTTLE_POS"),
    ("avanco_graus", "TIMING_ADVANCE"),
    ("pressao_combustivel_kpa", "FUEL_RAIL_PRESSURE_DIRECT"),
    ("pedal_pct", "ACCELERATOR_POS_D"),
]
# Mudam devagar: um deles por volta, em rodízio.
LENTOS = [
    ("velocidade_kmh", "SPEED"),
    ("temp_agua_c", "COOLANT_TEMP"),
    ("temp_oleo_c", "OIL_TEMP"),
    ("temp_ar_c", "INTAKE_TEMP"),
]


def conectar(obd, porta):
    # fast=False e timeout maior: recomendação do python-OBD para Bluetooth instável.
    con = obd.OBD(porta, fast=False, timeout=30)
    if not con.is_connected():
        sys.exit("Não conectou no carro. Confira o adaptador, a ignição ligada e a porta (--porta).")
    return con


def comando(obd, con, nome):
    if not obd.commands.has_name(nome):
        return None
    cmd = obd.commands[nome]
    return cmd if con.supports(cmd) else None


def numero(resposta):
    if resposta is None or resposta.is_null():
        return ""
    valor = getattr(resposta.value, "magnitude", resposta.value)
    try:
        return round(float(valor), 2)
    except (TypeError, ValueError):
        return ""


def texto(valor):
    if isinstance(valor, (bytes, bytearray)):
        return valor.decode("ascii", "replace").strip("\x00 ")
    return str(valor)


def info(obd, con):
    rotulos = [
        ("Códigos gravados", "GET_DTC"),
        ("Códigos pendentes", "GET_CURRENT_DTC"),
        ("Número da calibração", "CALIBRATION_ID"),
        ("CVN", "CVN"),
    ]
    for rotulo, nome in rotulos:
        cmd = obd.commands[nome] if obd.commands.has_name(nome) else None
        if cmd is None:
            print(f"{rotulo}: este python-OBD não tem esse comando")
            continue
        r = con.query(cmd, force=True)
        if r.is_null():
            print(f"{rotulo}: a central não respondeu")
        elif nome.endswith("DTC"):
            print(f"{rotulo}: " + (", ".join(c for c, _ in r.value) or "nenhum"))
        else:
            print(f"{rotulo}: {texto(r.value)}")


def gravar(obd, con, pasta):
    rapidos = [(c, comando(obd, con, n)) for c, n in RAPIDOS]
    lentos = [(c, comando(obd, con, n)) for c, n in LENTOS]
    faltam = [c for c, cmd in rapidos + lentos if cmd is None]
    rapidos = [x for x in rapidos if x[1]]
    lentos = [x for x in lentos if x[1]]
    if not any(c == "giro_rpm" for c, _ in rapidos):
        sys.exit("A central não informou o giro. Sem ele não dá para achar o corte.")
    if faltam:
        print("A central não libera: " + ", ".join(faltam))

    pasta.mkdir(parents=True, exist_ok=True)
    arquivo = pasta / datetime.now().strftime("%Y-%m-%d_%H-%M-%S.csv")
    colunas = ["tempo_s"] + [c for c, _ in rapidos + lentos]
    ultimos = {c: "" for c, _ in lentos}
    linhas = 0
    inicio = time.monotonic()
    print(f"Gravando em {arquivo}. Ctrl+C para parar.")
    with arquivo.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=colunas)
        w.writeheader()
        try:
            while con.is_connected():
                linha = {"tempo_s": round(time.monotonic() - inicio, 3)}
                for c, cmd in rapidos:
                    linha[c] = numero(con.query(cmd))
                if lentos:
                    c, cmd = lentos[linhas % len(lentos)]
                    ultimos[c] = numero(con.query(cmd))
                w.writerow({**linha, **ultimos})
                f.flush()
                linhas += 1
                if linhas % 5 == 0:
                    print(f"\r{linha['tempo_s']:7.1f} s  giro {linha['giro_rpm']}      ", end="", flush=True)
            print("\nO adaptador desconectou.")
        except KeyboardInterrupt:
            pass
    duracao = time.monotonic() - inicio
    print(f"\n{linhas} linhas em {duracao:.0f} s ({linhas / max(duracao, 0.001):.1f} por segundo).")
    print(f"Agora rode: python scripts/analisar.py {arquivo}")


def main():
    p = argparse.ArgumentParser(description="Grava dados do Jeep em CSV (só leitura).")
    p.add_argument("--porta", help="ex.: /dev/ttyUSB0 ou /dev/rfcomm0")
    p.add_argument("--info", action="store_true", help="lê códigos, calibração e CVN e sai")
    p.add_argument("--pasta", type=Path, default=Path(__file__).resolve().parent.parent / "dados")
    a = p.parse_args()
    try:
        import obd
    except ImportError:
        sys.exit("Falta o python-OBD. Veja docs/omarchy.md ou rode: pip install -r requirements.txt")
    con = conectar(obd, a.porta)
    try:
        info(obd, con) if a.info else gravar(obd, con, a.pasta)
    finally:
        con.close()


if __name__ == "__main__":
    main()
