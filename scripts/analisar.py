#!/usr/bin/env python3
"""Acha os cortes de giro num CSV e mostra qual sinal mudou primeiro.

  python scripts/analisar.py dados/2027-01-05_10-00-00.csv
  python scripts/analisar.py arquivo.csv --giro 4000

Aceita o CSV do gravar.py e o do AndrOBD (vírgula, ponto e vírgula ou tabulação).
Gera um gráfico por corte e um resumo.md em resultados/. É uma pista, não um laudo.
"""
import argparse
import csv
import re
import sys
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# A ordem importa: a primeira coluna que casar fica com o sinal.
COLUNAS = {
    "tempo": r"^(tempo|time|timestamp|zeit|data|date)",
    "giro": r"giro|rpm|engine speed|motordrehzahl",
    "combustivel": r"(combust|fuel|kraftstoff).*(press|druck)|press.*(combust|fuel)|rail",
    "pressao": r"press.*coletor|coletor.*kpa|tubo distribuidor|press.*admiss|intake.*press|manifold|\bmap\b|boost|saugrohr",
    "pedal": r"pedal|accelerator|throttle position [def]$|gaspedal",
    "borboleta": r"borboleta|posi[cç][aã]o.*acelerador|throttle|drossel",
    "avanco": r"avan[cç]o|timing|ignition adv|spark|z[uü]nd",
    "velocidade": r"velocidade|vehicle speed|\bspeed\b|geschw",
    "agua": r"[aá]gua|arrefecimento|coolant|k[uü]hl",
    "oleo": r"oleo|[oó]leo|\boil\b|[oö]ltemp",
}
NOMES = {
    "giro": "Giro (rpm)", "pressao": "Pressão no coletor", "combustivel": "Pressão de combustível",
    "borboleta": "Borboleta", "avanco": "Avanço de ignição", "pedal": "Pedal",
}
# Queda que conta como mudança: fração do valor anterior, ou graus no caso do avanço.
QUEDA = {"pressao": 0.10, "combustivel": 0.12, "borboleta": 0.15, "avanco": 6.0}
PISTA = {
    "pressao": "Turbo: ver mangueiras, wastegate e válvula de alívio. Mapa que pede pressão demais também causa isso.",
    "combustivel": "Combustível: medir a linha de baixa e a de alta sob carga.",
    "borboleta": "A central está se protegendo. Passar scanner completo e ler os códigos pendentes.",
    "avanco": "A central tirou avanço. Pode ser batida de pino, combustível ruim, temperatura ou limite do mapa.",
}
PRIVADO = re.compile(r"\b(lat|lon|latitude|longitude|gps|vin|chassi)\b", re.I)
CHASSI = re.compile(r"\b(?=[A-Z0-9]*\d)(?=[A-Z0-9]*[A-Z])[A-HJ-NPR-Z0-9]{17}\b")


def avisar_privado(bruto):
    cabecalho = bruto.splitlines()[0] if bruto else ""
    achados = [m.group(0) for m in PRIVADO.finditer(cabecalho.replace("_", " "))]
    if CHASSI.search(bruto):
        achados.append("um código de 17 caracteres que parece chassi")
    if achados:
        print("ATENÇÃO: antes de publicar, tire do CSV: " + ", ".join(achados), file=sys.stderr)


def para_numero(s):
    if pd.api.types.is_numeric_dtype(s):
        return s.astype(float)
    t = s.astype(str).str.strip().str.replace(r"[^\d,.\-+eE]", "", regex=True)
    if t.str.contains(",").any() and not t.str.contains(r"\.").any():
        t = t.str.replace(",", ".")
    return pd.to_numeric(t, errors="coerce")


def para_segundos(s):
    n = pd.to_numeric(s.astype(str).str.replace(",", "."), errors="coerce")
    if n.notna().mean() > 0.9:
        n = n - n.dropna().iloc[0]
        passo = n.diff().median()
        return n / 1000 if passo > 20 else n  # passo grande assim só faz sentido em milissegundos
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        d = pd.to_datetime(s, errors="coerce")
    if d.notna().mean() < 0.9:
        sys.exit("Não entendi a coluna de tempo. Mande um trecho do CSV para o Claude ajustar.")
    return (d - d.dropna().iloc[0]).dt.total_seconds()


def ler(caminho):
    bruto = caminho.read_text(encoding="utf-8-sig", errors="replace")
    avisar_privado(bruto)
    try:
        sep = csv.Sniffer().sniff(bruto.splitlines()[0], delimiters=",;\t").delimiter
    except (csv.Error, IndexError):
        sep = ","
    # O AndrOBD pula o campo quando um sinal não tem leitura, e aí as colunas da linha andam para o lado.
    linhas = [x for x in csv.reader(bruto.splitlines(), delimiter=sep) if x]
    certas = [x for x in linhas[1:] if len(x) == len(linhas[0])]
    if len(certas) < len(linhas) - 1:
        fora = len(linhas) - 1 - len(certas)
        print(f"ATENÇÃO: {fora} linha(s) com colunas faltando foram ignoradas.", file=sys.stderr)
    if len(certas) < 3:
        sys.exit("O CSV veio com as colunas desencontradas. Grave de novo marcando só sinais que mostram número.")
    df = pd.DataFrame(certas, columns=[c.strip() or f"vazia{i}" for i, c in enumerate(linhas[0])])
    mapa = {}
    for sinal, padrao in COLUNAS.items():
        for col in df.columns:
            if col not in mapa.values() and re.search(padrao, str(col).replace("_", " "), re.I):
                mapa[sinal] = col
                break
    faltam = [s for s in ("tempo", "giro") if s not in mapa]
    if faltam:
        sys.exit(f"Não achei a coluna de {' e '.join(faltam)}. Colunas do arquivo: {list(df.columns)}")
    out = pd.DataFrame({"tempo": para_segundos(df[mapa["tempo"]])})
    for sinal, col in mapa.items():
        if sinal != "tempo":
            out[sinal] = para_numero(df[col])
    out = out.dropna(subset=["tempo"]).sort_values("tempo").drop_duplicates("tempo")
    out = out.ffill().dropna(subset=["giro"]).reset_index(drop=True)
    return out, mapa


def achar_quedas(df, giro):
    """Momentos em que o giro estava perto do limite e caiu mais de 6% em até 1,2 s."""
    t, r = df["tempo"].to_numpy(), df["giro"].to_numpy()
    quedas, livre = [], -np.inf
    for i in range(1, len(df) - 1):
        if t[i] < livre or r[i] < giro * 0.9 or r[i] < r[i - 1] or r[i + 1] >= r[i]:
            continue
        depois = (t > t[i]) & (t <= t[i] + 1.2)
        if depois.any() and r[depois].min() < r[i] * 0.94:
            quedas.append(i)
            livre = t[i] + 3
    return quedas


def classificar(df, i):
    t0 = df["tempo"][i]
    perto = df[(df["tempo"] >= t0 - 0.7) & (df["tempo"] <= t0 + 0.7)]
    antes = df[(df["tempo"] >= t0 - 2) & (df["tempo"] <= t0)]
    depois = df[(df["tempo"] > t0) & (df["tempo"] <= t0 + 2)]
    if "pedal" in df and perto["pedal"].min() < antes["pedal"].max() * 0.75:
        return "pé aliviado"
    if "velocidade" in df and len(depois) > 2:
        caiu = depois["giro"].min() < df["giro"][i] * 0.8
        voltou = depois["giro"].iloc[-1] > df["giro"][i] * 0.93
        if caiu and not voltou and depois["velocidade"].iloc[-1] > df["velocidade"][i]:
            return "parece troca de marcha"
    return "corte"


def inicio_da_queda(df, sinal, t0, passo):
    """Tempo, relativo ao corte, em que o sinal começou a cair. None se não caiu."""
    j = df[(df["tempo"] >= t0 - 2) & (df["tempo"] <= t0 + max(0.3, passo))]
    if len(j) < 3:
        return None
    v, t = j[sinal].to_numpy(), j["tempo"].to_numpy()
    topo = 0
    for k in range(1, len(v)):
        if v[k] >= v[topo]:
            topo = k
            continue
        queda = v[topo] - v[k]
        limite = QUEDA[sinal] if sinal == "avanco" else abs(v[topo]) * QUEDA[sinal]
        if limite > 0 and queda >= limite:
            return round(float(t[topo] - t0), 2)
    return None


def desenhar(df, i, giro, destino):
    t0 = df["tempo"][i]
    j = df[(df["tempo"] >= t0 - 5) & (df["tempo"] <= t0 + 5)]
    sinais = [s for s in NOMES if s in df and j[s].notna().any()]
    fig, eixos = plt.subplots(len(sinais), 1, figsize=(9, 1.7 * len(sinais) + 0.8), sharex=True, squeeze=False)
    for ax, s in zip(eixos[:, 0], sinais):
        ax.plot(j["tempo"] - t0, j[s], color="#b81f17" if s == "giro" else "#1a1717", lw=1.8, marker=".", ms=4)
        ax.axvline(0, color="#8d8583", lw=1, ls="--")
        ax.set_title(NOMES[s], loc="left", fontsize=10)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.25)
    eixos[0, 0].axhline(giro, color="#b81f17", lw=0.8, alpha=0.5)
    eixos[-1, 0].set_xlabel("segundos a partir do corte")
    fig.tight_layout()
    fig.savefig(destino, dpi=130)
    plt.close(fig)


def analisar(caminho, giro, pasta):
    df, mapa = ler(caminho)
    passo = float(df["tempo"].diff().median())
    pasta = pasta / caminho.stem
    pasta.mkdir(parents=True, exist_ok=True)
    txt = [f"# Análise de {caminho.name}", "",
           f"- Duração: {df['tempo'].iloc[-1]:.0f} s, uma leitura a cada {passo:.2f} s",
           f"- Giro máximo: {df['giro'].max():.0f} rpm",
           "- Sinais encontrados: " + ", ".join(s for s in mapa if s != "tempo")]
    faltam = [NOMES[s] for s in ("pressao", "combustivel", "borboleta", "avanco", "pedal") if s not in mapa]
    if faltam:
        txt.append("- Faltaram: " + ", ".join(faltam))
    for s, nome in (("agua", "água"), ("oleo", "óleo")):
        if s in df and df[s].notna().any():
            txt.append(f"- Temperatura da {nome}: {df[s].min():.0f} a {df[s].max():.0f} °C" if s == "agua"
                       else f"- Temperatura do {nome}: {df[s].min():.0f} a {df[s].max():.0f} °C")
            if df[s].min() <= -30:
                txt.append(f"  - Leitura perto de -40 °C costuma ser sensor ou fio de {nome} com defeito.")
    if "pressao" in df and df["pressao"].max() >= 254:
        txt.append("- A pressão no coletor bateu em 255 kPa, o teto dessa leitura. Acima disso ela fica cega.")

    cortes = []
    for n, i in enumerate(achar_quedas(df, giro), 1):
        tipo, t0 = classificar(df, i), df["tempo"][i]
        imagem = f"queda-{n}.png"
        desenhar(df, i, giro, pasta / imagem)
        txt += ["", f"## Queda {n}: {tipo}", "", f"Aos {t0:.1f} s, com {df['giro'][i]:.0f} rpm.", ""]
        if tipo == "corte":
            inicios = {s: inicio_da_queda(df, s, t0, passo) for s in QUEDA if s in df}
            mudou = sorted((v, s) for s, v in inicios.items() if v is not None)
            cortes.append((df["giro"][i], mudou))
            if not mudou:
                txt.append("Nenhum dos sinais gravados caiu antes ou junto do corte.")
            for v, s in mudou:
                quando = f"{abs(v):.2f} s antes" if v < -passo else "junto do corte"
                txt.append(f"- {NOMES[s]}: começou a cair {quando}")
        txt += ["", f"![Gráfico da queda {n}]({imagem})"]

    txt += ["", "## Conclusão", ""]
    if not cortes:
        txt.append(f"Nenhum corte claro perto de {giro} rpm. Confira se o teste chegou lá com o pé firme no acelerador.")
    else:
        giros = [g for g, _ in cortes]
        txt.append(f"{len(cortes)} corte(s), entre {min(giros):.0f} e {max(giros):.0f} rpm.")
        primeiros = [m[0][1] for _, m in cortes if m]
        empate = any(len(m) > 1 and m[1][0] - m[0][0] <= passo for _, m in cortes)
        if primeiros:
            s = max(set(primeiros), key=primeiros.count)
            txt += ["", f"**Quem mais mudou primeiro: {NOMES[s]}** ({primeiros.count(s)} de {len(cortes)}).", "", PISTA[s]]
            if s == "borboleta" and "pedal" not in mapa:
                txt += ["", "Sem o sinal do pedal, isso também pode ser só o motorista aliviando o pé."]
            if empate:
                txt += ["", "Houve empate: dois sinais caíram dentro de uma mesma leitura. A ordem entre eles não é "
                        "confiável. Repita gravando menos sinais."]
        elif faltam:
            txt += ["", "Nada caiu, mas faltaram sinais. Não dá para apontar o mapa ainda."]
        elif len(cortes) >= 2 and max(giros) - min(giros) <= 150:
            txt += ["", "**Nada caiu e o corte vem sempre no mesmo giro.** Aponta para limite no mapa ou proteção por "
                    "temperatura. Compare as temperaturas acima."]
        else:
            txt += ["", "Nada caiu. Repita o teste para ver se o corte vem sempre no mesmo giro."]
    if passo > 0.5:
        txt += ["", f"Atenção: uma leitura a cada {passo:.1f} s é lenta. Grave menos sinais para ver a ordem com clareza."]
    resumo = "\n".join(txt) + "\n"
    (pasta / "resumo.md").write_text(resumo, encoding="utf-8")
    print(resumo)
    print(f"Salvo em {pasta}")
    return cortes


def main():
    p = argparse.ArgumentParser(description="Acha cortes de giro num CSV e aponta o primeiro sinal que mudou.")
    p.add_argument("csv", type=Path)
    p.add_argument("--giro", type=int, default=4000, help="giro do corte (padrão: 4000)")
    p.add_argument("--saida", type=Path, default=Path(__file__).resolve().parent.parent / "resultados")
    a = p.parse_args()
    if not a.csv.is_file():
        sys.exit(f"Arquivo não encontrado: {a.csv}")
    analisar(a.csv, a.giro, a.saida)


if __name__ == "__main__":
    main()
