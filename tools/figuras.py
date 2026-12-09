"""Regenera los gráficos del manuscrito desde los datos distribuidos."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

root = Path(__file__).resolve().parents[1]
data = root / "datos"
output = data / "figuras"
output.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
ink, teal, blue, grid = "#15313b", "#076b65", "#4774a0", "#d6e0e3"


def decimal(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def save(fig, name):
    fig.savefig(output / (name + ".png"), dpi=280, facecolor="white",
                metadata={"Software": "Calculadora VIS Perú"})
    plt.close(fig)


with (data / "cronologia.csv").open(encoding="utf-8", newline="") as source:
    marks = list(csv.DictReader(source))
fig, ax = plt.subplots(figsize=(8.5, 3.75))
fig.subplots_adjust(left=.01, right=.99, top=.99, bottom=.05)
ax.set(xlim=(0, 9), ylim=(-.63, len(marks) - .38))
ax.axis("off")
ax.plot([2.65, 2.65], [0, len(marks) - 1], color="#729099", linewidth=1)
for i, mark in enumerate(marks):
    y = len(marks) - i - 1
    ax.plot([.02, 8.95], [y - .46, y - .46], linewidth=.5, color=grid)
    ax.scatter([2.65], [y], s=31, color=teal, edgecolor="white", linewidth=1, zorder=3)
    ax.text(.06, y, mark["periodo"], va="center", fontsize=9.3, color=ink, weight="bold")
    ax.text(2.93, y + .16, mark["hito"], va="center", fontsize=10.2, color=ink, weight="bold")
    ax.text(2.93, y - .18, mark["evidencia"], va="center", fontsize=8.3, color=ink)
save(fig, "figura_1")

results = json.loads((data / "resultados.json").read_text())["resultados"]
a, b = results[:2]
fig, axs = plt.subplots(2, 2, figsize=(8.5, 3.85))
fig.subplots_adjust(left=.07, right=.97, top=.91, bottom=.09, wspace=.24, hspace=.66)
for ax, (field, label, unit, digits) in zip(axs.flat, (
    ("areaUtilPersona", "Área útil", "m²/persona", 2),
    ("horasAgua", "Disponibilidad de agua", "h/día", 0),
    ("parquePorUsuario", "Parque operativo", "m²/usuario", 1),
    ("coberturaEscolar", "Cobertura escolar", "%", 0),
), strict=True):
    values = [a[field], b[field]]
    ax.barh([0, 1], values, color=[blue, teal], height=.52)
    ax.set(yticks=[0, 1], yticklabels=["A", "B"], xlim=(0, max(values) * 1.42))
    ax.invert_yaxis()
    ax.set_title(f"{label} ({unit})", loc="left", color=ink, weight="bold")
    for i, value in enumerate(values):
        ax.text(value + max(values) * .04, i, decimal(value, digits), va="center", color=ink)
    ax.tick_params(axis="both", length=0, labelbottom=False)
    for spine in ax.spines.values():
        spine.set_visible(False)
save(fig, "figura_2")

fig, ax = plt.subplots(figsize=(8.5, 3.95))
fig.subplots_adjust(left=.17, right=.96, top=.965, bottom=.29)
rows = [a, b, next(row for row in results if row["id"] == "A-movilidad")]
offsets = [0, 0, 0]
for identifier, label, color in [
    ("cuota", "Cuota", blue), ("servicios", "Servicios", "#228671"),
    ("mantenimiento", "Mantenimiento", "#4b5b67"), ("movilidad", "Movilidad", "#a04b23"),
]:
    values = [r["costos"][identifier] for r in rows]
    ax.barh(range(3), values, left=offsets, color=color, height=.5, label=label)
    for i, (v, left) in enumerate(zip(values, offsets, strict=True)):
        ax.text(left + v / 2, i, str(v), ha="center", va="center", color="white",
                fontsize=8.4, weight="bold")
    offsets = [left + v for left, v in zip(offsets, values, strict=True)]
for i, row in enumerate(rows):
    ax.text(offsets[i] + 16, i - .04, f"S/ {offsets[i]}   {decimal(row['cargaConMovilidad'])} %",
            color=ink, fontsize=9, weight="bold", va="center")
    ax.text(offsets[i] + 16, i + .19, "Índice " + decimal(row["indice"]), color=ink, fontsize=8)
ax.set(yticks=[0, 1, 2], yticklabels=["A", "B", "A con\nmovilidad de B"], xlim=(0, 1320),
       xlabel="Gasto mensual (S/)")
ax.invert_yaxis()
ax.tick_params(axis="both", length=0)
ax.xaxis.grid(True, color=grid, linewidth=.5)
ax.set_axisbelow(True)
for spine in ax.spines.values():
    spine.set_visible(False)
legend = fig.legend(ncol=4, loc="lower center", bbox_to_anchor=(.57, .035),
                    frameon=False, fontsize=8.4)
fig.set_dpi(280)
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
for item in [*ax.get_yticklabels(), ax.xaxis.label, legend, *ax.texts]:
    extent = item.get_window_extent(renderer)
    assert extent.x0 >= 0 and extent.y0 >= 0 and extent.x1 <= fig.bbox.width and extent.y1 <= fig.bbox.height, item
save(fig, "figura_3")
