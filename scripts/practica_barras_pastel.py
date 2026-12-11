# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Ejecutar DESDE LA RAÍZ del repositorio:
#   python scripts/practica_barras_pastel.py
# Lee data/ventas_diarias.csv y guarda 6 gráficos en figuras/.
# Requiere: pandas, matplotlib  (pip install pandas matplotlib)

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
COLORES_REGION = {"Sierra": AZUL, "Costa": ORO}
PALETA = ["#205080", "#8a6d1f", "#4a7c59", "#9b4d5a", "#5a6b8a"]
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)
miles = FuncFormatter(lambda x, _: f"{x:,.0f}")


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  figuras/{nombre}.png")


def main():
    # ---- TODO 1: carga y comprobación ----
    ventas = pd.read_csv("data/ventas_diarias.csv", parse_dates=["fecha"])
    print(ventas.shape)          # esperado: (280, 5)
    print(ventas.head())
    print(ventas.dtypes)
    assert len(ventas) == 280
    print("Sucursales:", ventas["sucursal"].nunique())   # 5
    print("Días por sucursal:\n", ventas.groupby("sucursal").size())  # 56 c/u

    # ---- TODO 2: tablas de frecuencia ----
    def frecuencia(columna):
        abs_ = ventas[columna].value_counts()
        rel = ventas[columna].value_counts(normalize=True)
        tabla = pd.DataFrame({"frecuencia_absoluta": abs_,
                              "frecuencia_relativa": rel.round(4)})
        assert tabla["frecuencia_absoluta"].sum() == 280
        assert abs(tabla["frecuencia_relativa"].sum() - 1.0) < 0.001
        return tabla

    frec_region = frecuencia("region")
    frec_sucursal = frecuencia("sucursal")
    print("\nDías por región:\n", frec_region)
    print("\nDías por sucursal:\n", frec_sucursal)

    # ---- TODO 3: barras de días por región (base: días) ----
    dias_region = frec_region["frecuencia_absoluta"].sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    dias_region.plot(kind="bar", ax=ax,
                     color=[COLORES_REGION[r] for r in dias_region.index])
    ax.set_title("Días de venta registrados por región (base: días)")
    ax.set_xlabel("Región"); ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200); ax.tick_params(axis="x", rotation=0)
    for i, v in enumerate(dias_region):
        ax.text(i, v + 4, str(v), ha="center", fontweight="bold")
    guardar(fig, "barras_dias_region")

    # ---- TODO 4: barras de días por sucursal (horizontales) ----
    dias_suc = frec_sucursal["frecuencia_absoluta"].sort_values()  # asc: mayor arriba
    fig, ax = plt.subplots(figsize=(7, 4.5))
    dias_suc.plot(kind="barh", ax=ax, color=PALETA)
    ax.set_title("Días de venta registrados por sucursal (base: días)")
    ax.set_xlabel("Días registrados"); ax.set_ylabel("Sucursal")
    ax.set_xlim(0, 65)
    for i, v in enumerate(dias_suc):
        ax.text(v + 1, i, str(v), va="center", fontweight="bold")
    guardar(fig, "barras_dias_sucursal")

    # ---- TODO 5: volumen y venta media por día (base: dólares) ----
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)
    comparativa = pd.DataFrame({
        "dias": dias_region,
        "pct_dias": (dias_region / 280 * 100).round(1),
        "ventas_usd": vol_region,
        "pct_volumen": (vol_region / vol_region.sum() * 100).round(1),
    })
    comparativa["venta_media_por_dia"] = (
        comparativa["ventas_usd"] / comparativa["dias"]).round(2)
    print("\nComparación días vs. volumen por región:\n", comparativa)
    print("\nVolumen por sucursal (USD):\n", vol_sucursal)
    print("\nParticipación por sucursal (%):\n",
          (vol_sucursal / vol_sucursal.sum() * 100).round(1))

    # ---- TODO 6a: barras de volumen por región ----
    fig, ax = plt.subplots(figsize=(7, 4.5))
    vol_region.plot(kind="bar", ax=ax,
                    color=[COLORES_REGION[r] for r in vol_region.index])
    ax.set_title("Ventas totales por región (base: dólares)")
    ax.set_xlabel("Región"); ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, vol_region.max() * 1.15)
    ax.yaxis.set_major_formatter(miles)
    ax.tick_params(axis="x", rotation=0)
    for i, v in enumerate(vol_region):
        ax.text(i, v * 1.02, f"${v:,.0f}", ha="center", fontweight="bold")
    guardar(fig, "barras_volumen_region")

    # ---- TODO 6b: barras de volumen por sucursal (horizontales, ordenadas) ----
    vol_suc_asc = vol_sucursal.sort_values()
    fig, ax = plt.subplots(figsize=(7, 4.5))
    vol_suc_asc.plot(kind="barh", ax=ax, color=PALETA)
    ax.set_title("Ventas totales por sucursal (base: dólares)")
    ax.set_xlabel("Ventas (USD)"); ax.set_ylabel("Sucursal")
    ax.set_xlim(0, vol_suc_asc.max() * 1.22)
    ax.xaxis.set_major_formatter(miles)
    for i, v in enumerate(vol_suc_asc):
        ax.text(v * 1.02, i, f"${v:,.0f}", va="center", fontweight="bold")
    guardar(fig, "barras_volumen_sucursal")

    # ---- TODO 7: pastel de región (proporción de días) ----
    fig, ax = plt.subplots(figsize=(6, 4.5))
    dias_region.plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90,
                     colors=[COLORES_REGION[r] for r in dias_region.index],
                     ylabel="")
    ax.set_title("Proporción de días por región (base: días)")
    guardar(fig, "pastel_dias_region")

    # ---- TODO 8: pastel de sucursal (participación por volumen) ----
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    vol_sucursal.plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90,
                      colors=PALETA, ylabel="")
    ax.set_title("Participación en ventas por sucursal (base: dólares)")
    guardar(fig, "pastel_volumen_sucursal")

    # ---- TODO 9: cierre ----
    print("\nListo: 6 gráficos en figuras/. Copia las tablas impresas al informe.md")


if __name__ == "__main__":
    main()
