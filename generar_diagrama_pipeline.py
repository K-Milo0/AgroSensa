# -*- coding: utf-8 -*-
"""Genera el diagrama del pipeline CI/CD de AgroSensa."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(14, 9))
ax.set_xlim(0, 14)
ax.set_ylim(0, 9)
ax.axis("off")

COLOR_DEV   = "#e3f2fd"
COLOR_CI    = "#fff3e0"
COLOR_CD    = "#e8f5e9"
COLOR_PROD  = "#f3e5f5"
COLOR_LINE  = "#1976d2"
COLOR_TEXT  = "#222222"

def box(x, y, w, h, text, facecolor, fontsize=9, text_color="#222222", bold=False, border="#1976d2"):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                       linewidth=1.4, edgecolor=border, facecolor=facecolor)
    ax.add_patch(p)
    ax.text(x + w/2, y + h/2, text, ha="center", va="center",
            fontsize=fontsize, color=text_color, fontweight="bold" if bold else "normal",
            wrap=True)

def arrow(x1, y1, x2, y2, color=COLOR_LINE, label=None, label_pos=None):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=15,
                        linewidth=1.6, color=color, shrinkA=4, shrinkB=4)
    ax.add_patch(a)
    if label:
        lx = (x1 + x2) / 2 + (label_pos[0] if label_pos else 0)
        ly = (y1 + y2) / 2 + (label_pos[1] if label_pos else 0)
        ax.text(lx, ly, label, ha="center", va="center", fontsize=8,
                color=color, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor=color, alpha=0.9))

# Título
ax.text(7, 8.6, "PIPELINE CI/CD - AGROSENSA (GitHub Actions)", ha="center", fontsize=16,
        fontweight="bold", color="#1B5E20")

# ===== Rama de desarrollo =====
ax.text(2.5, 7.6, "RAMA DE DESARROLLO", ha="center", fontsize=11, fontweight="bold", color="#1976d2")
box(0.5, 6.6, 4, 0.9, "Commit del feature dummy\nen rama develop", COLOR_DEV)
arrow(2.5, 6.6, 2.5, 6.1)

# ===== Pull Request =====
ax.text(7, 7.6, "PULL REQUEST", ha="center", fontsize=11, fontweight="bold", color="#1976d2")
box(5, 6.6, 4, 0.9, "PR de develop → main", COLOR_DEV)
arrow(7, 6.6, 7, 6.1)

# ===== CI =====
ax.text(7, 5.4, "INTEGRACIÓN CONTINUA (CI)", ha="center", fontsize=11, fontweight="bold", color="#E65100")
box(5, 4.4, 4, 0.9, "Linter (ESLint)", COLOR_CI)
box(5, 3.4, 4, 0.9, "Pruebas (3+ Vitest)", COLOR_CI)
box(5, 2.4, 4, 0.9, "Auditoría (npm audit)", COLOR_CI)
box(5, 1.4, 4, 0.9, "Build Docker", COLOR_CI)

arrow(7, 4.4, 7, 3.9)
arrow(7, 3.4, 7, 2.9)
arrow(7, 2.4, 7, 1.9)

# Check rojo/verde
arrow(7, 1.4, 7, 0.9)
ax.text(7.6, 1.15, "¿Checks en verde?", fontsize=9, color="#E65100", fontweight="bold")

# ===== Aprobación =====
box(10.5, 6.6, 3, 0.9, "Aprobación\nOtro integrante revisa", COLOR_DEV)
arrow(7, 6.1, 12, 6.6)

# ===== Merge =====
box(7, 0.2, 4, 0.6, "Merge en main (rama protegida)", COLOR_CD, fontsize=9)
arrow(7, 0.9, 7, 0.8)

# ===== CD =====
ax.text(7, -0.8, "DESPLIEGUE CONTINUO (CD)", ha="center", fontsize=11, fontweight="bold", color="#2E7D32")
box(5, -1.8, 4, 0.9, "Despliegue automático a producción", COLOR_CD)
box(5, -2.8, 4, 0.9, "URL pública con HTTPS", COLOR_CD)
box(5, -3.8, 4, 0.9, "Verificación: curl -f /health", COLOR_CD)

arrow(7, 0.2, 7, -1.4)
arrow(7, -1.8, 7, -2.3)
arrow(7, -2.8, 7, -3.3)

# ===== Producción =====
box(7, -4.8, 4, 0.9, "Cambio visible en producción\nURL pública con versión", COLOR_PROD, border="#7B1FA2")
arrow(7, -3.8, 7, -4.4)

# ===== Retroalimentación =====
arrow(2.5, 6.1, 7, 7.0, color="#757575")
ax.text(4.5, 6.7, "Si falla: corregir en develop", fontsize=8, color="#757575", style="italic")

# Leyenda
legend_items = [
    mpatches.Patch(color=COLOR_DEV, label='Desarrollo / PR'),
    mpatches.Patch(color=COLOR_CI, label='CI (etapas bloqueantes)'),
    mpatches.Patch(color=COLOR_CD, label='CD (despliegue)'),
    mpatches.Patch(color=COLOR_PROD, label='Producción'),
]
ax.legend(handles=legend_items, loc='lower left', fontsize=9, frameon=True)

plt.tight_layout()
plt.savefig("diagrama_pipeline_agrosensa.png", dpi=200, bbox_inches="tight", facecolor="white")
print("Diagrama del pipeline generado: diagrama_pipeline_agrosensa.png")
