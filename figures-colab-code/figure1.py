import matplotlib.pyplot as plt

dados = [
    ("S04", 20.9, 33.4, "A"), ("S10", 24.1, 52.6, "A"),
    ("S13", 25.3, 59.3, "A"), ("S11", 24.7, 64.7, "A"),
    ("S14", 71.3, 75.9, "B"), ("S08", 75.7, 87.1, "B"),
    ("S03", 85.1, 88.4, "B"), ("S17", 48.5, 94.5, "B"),
]
estilo = {"A": ("#257DE0", "o", "LLM classifica candidatos"),
          "B": ("#F47230", "s", "LLM + etapas adicionais")}

plt.rcParams["font.family"] = "serif"
fig, ax = plt.subplots(figsize=(3.4, 2.6))  # largura de uma coluna (~8,6 cm)

for i, (estudo, mn, mx, g) in enumerate(dados):
    y = len(dados) - i
    cor, marcador, _ = estilo[g]
    ax.plot([mn, mx], [y, y], color=cor, linewidth=2)
    ax.plot([mn, mx], [y, y], marcador, color=cor, markersize=5)
    ax.text(101, y, f"{mn:.1f}–{mx:.1f}".replace(".", ","), va="center", fontsize=7)

ax.set_yticks(range(len(dados), 0, -1))
ax.set_yticklabels([d[0] for d in dados], fontsize=8)
ax.axhline(4.5, color="gray", linestyle="--", linewidth=0.8)
ax.set_xlim(0, 100)
ax.set_xlabel("F1 (%) — menor e maior valor reportado", fontsize=8)
ax.tick_params(axis="x", labelsize=7)
ax.grid(axis="x", color="#dddddd", linewidth=0.6)
ax.set_axisbelow(True)
for lado in ["top", "right", "left"]:
    ax.spines[lado].set_visible(False)

for g in ["A", "B"]:
    cor, marcador, nome = estilo[g]
    ax.plot([], [], marcador + "-", color=cor, label=nome)
ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, 1.18), ncol=2, frameon=False)

plt.tight_layout()
plt.savefig("figura_f1.pdf", bbox_inches="tight")  # PDF vetorial, ideal para LaTeX
plt.show()