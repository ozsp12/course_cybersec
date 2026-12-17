"""Gera os dados e o gráfico do exercício de triagem da Aula 01."""

import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path
from random import Random

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ASSETS = Path(__file__).resolve().parent / "assets"
CAPACIDADE_POR_MIL = 25
REGRAS = {"A": 4, "B": 3}


def gerar_janelas():
    """Monta o cenário simulado e preserva os dois exemplos de abertura."""
    sorteio = Random(42)
    faixas = [
        # Rotulo, minimo de falhas, maximo de falhas, numero de janelas.
        (0, 0, 2, 947),
        (0, 3, 3, 26),
        (0, 4, 6, 6),
        (1, 1, 2, 2),
        (1, 3, 3, 4),
        (1, 4, 6, 13),
    ]
    restantes = []
    for rotulo, minimo, maximo, quantidade in faixas:
        restantes.extend(
            (sorteio.randint(minimo, maximo), rotulo)
            for _ in range(quantidade)
        )
    sorteio.shuffle(restantes)
    amostras = [(4, 1), (1, 0), *restantes]
    inicio = datetime(2026, 4, 1, 8, tzinfo=timezone.utc)
    return [
        {
            "janela_id": f"J{i + 1:04d}",
            "conta": f"conta_{i % 100 + 1:03d}",
            "inicio_utc": (inicio + timedelta(minutes=5 * (i // 100))).isoformat(),
            "falhas": falhas,
            "requer_investigacao": rotulo,
        }
        for i, (falhas, rotulo) in enumerate(amostras)
    ]


# INICIOREGRA
def avaliar_regra(janelas, regra, limiar):
    pares = []
    for janela in janelas:
        rotulo = janela["requer_investigacao"]
        alerta = int(janela["falhas"] >= limiar)
        pares.append((rotulo, alerta))

    vp = pares.count((1, 1))
    fp = pares.count((0, 1))
    fn = pares.count((1, 0))
    vn = pares.count((0, 0))
    alertas = vp + fp
    return {
        "regra": regra,
        "limiar_falhas": limiar,
        "vp": vp,
        "fp": fp,
        "fn": fn,
        "vn": vn,
        "alertas": alertas,
        "precisao": vp / alertas if alertas else None,
        "sensibilidade": vp / (vp + fn) if vp + fn else None,
        "alertas_por_mil": 1000 * alertas / len(janelas),
    }
# FIMREGRA


def gravar_csv(caminho, linhas):
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(linhas[0]), lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(linhas)


def percentual_tex(taxa):
    if taxa is None:
        return r"\textemdash"
    return f"{100 * taxa:.0f}" + r"\%"


def gravar_linhas_latex(caminho, resultados):
    linhas = [r"\newcommand{\LinhasMetricas}{%"]
    for r in resultados:
        contagens = ("regra", "limiar_falhas", "vp", "fp", "fn", "vn", "alertas")
        celulas = [str(r[campo]) for campo in contagens]
        celulas.extend([percentual_tex(r["precisao"]), percentual_tex(r["sensibilidade"])])
        linhas.append(" & ".join(celulas) + r" \\%")
    linhas.append("}")
    caminho.write_text("\n".join(linhas) + "\n", encoding="utf-8")


def gerar_figura(caminho, resultados, numero_janelas):
    fig, ax = plt.subplots(figsize=(7.1, 3.0), layout="constrained")
    posicoes = list(range(len(resultados)))
    verdadeiros = [1000 * r["vp"] / numero_janelas for r in resultados]
    falsos = [1000 * r["fp"] / numero_janelas for r in resultados]

    barras_vp = ax.barh(posicoes, verdadeiros, color="#1c4b71", label="Verdadeiros positivos")
    barras_fp = ax.barh(
        posicoes, falsos, left=verdadeiros, color="#d7e2ec",
        edgecolor="#698196", hatch="//", label="Alertas falsos",
    )
    capacidade = ax.axvline(
        CAPACIDADE_POR_MIL, color="#3a414a", linestyle="--", linewidth=1.5,
        label=f"Capacidade de revisão ({CAPACIDADE_POR_MIL})",
    )
    for barras, valores, cor in (
        (barras_vp, verdadeiros, "white"),
        (barras_fp, falsos, "#20272e"),
    ):
        ax.bar_label(
            barras, labels=[f"{v:g}" if v else "" for v in valores],
            label_type="center", color=cor,
        )
    ax.set_yticks(
        posicoes,
        [f"Regra {r['regra']}  (≥ {r['limiar_falhas']} falhas)" for r in resultados],
    )
    ax.invert_yaxis()
    ax.set_xlabel("Alertas por mil janelas de autenticação")
    ax.set_xlim(0, 1.10 * max(CAPACIDADE_POR_MIL, *(r["alertas_por_mil"] for r in resultados)))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(
        handles=[barras_vp, barras_fp, capacidade],
        loc="upper center", bbox_to_anchor=(0.5, -0.26), ncols=3,
        frameon=False, fontsize=9,
    )
    fig.savefig(caminho, dpi=180)
    plt.close(fig)


def main():
    janelas = gerar_janelas()
    resultados = [
        avaliar_regra(janelas, regra, limiar)
        for regra, limiar in REGRAS.items()
    ]

    ASSETS.mkdir(parents=True, exist_ok=True)
    gravar_csv(ASSETS / "janelas_autenticacao.csv", janelas)
    gravar_csv(ASSETS / "metricas_limiares.csv", resultados)
    gravar_linhas_latex(ASSETS / "linhas_metricas.tex", resultados)
    gerar_figura(ASSETS / "comparacao_limiares.png", resultados, len(janelas))

    print(f"{len(janelas)} janelas sintéticas, {sum(j['requer_investigacao'] for j in janelas)} investigáveis.")
    for r in resultados:
        print(
            f"Regra {r['regra']} (≥ {r['limiar_falhas']} falhas): "
            f"{r['alertas']} alertas, {r['vp']} casos sinalizados, "
            f"{r['fp']} alertas falsos, {r['fn']} casos perdidos."
        )


if __name__ == "__main__":
    main()
