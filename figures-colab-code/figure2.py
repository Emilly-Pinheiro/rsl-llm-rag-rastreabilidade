import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "serif"

estudos = ["S03", "S04", "S08", "S09", "S10", "S11",
           "S12", "S13", "S14", "S15", "S16", "S17"]

limitacoes = {
    "Janela de contexto":        ["S04", "S08", "S10", "S13", "S14", "S15", "S17"],
    "Múltiplos arquivos":        ["S09", "S10", "S11", "S12", "S14", "S17"],
    "Alucinações / falsos pos.": ["S03", "S08", "S13", "S16"],
    "Custo":                     ["S10", "S13", "S14", "S16"],
    "Dependência de modelos":    ["S08", "S10", "S15", "S16"],
    "Esforço manual":            ["S03", "S08", "S11", "S13"],
    "Corte Top-k":               ["S04", "S10", "S11"],
}

cor = "#257DE0"
fig, ax = plt.subplots(figsize=(3.4, 2.3))  # uma coluna (~8,6 cm)

for i, (nome, lista) in enumerate(limitacoes.items()):
    for j, e in enumerate(estudos):
        if e in lista:
            ax.plot(j, i, "o", color=cor, markersize=5.5)
        else:
            ax.plot(j, i, "o", markerfacecolor="none",
                    markeredgecolor="#cccccc", markersize=5.5, markeredgewidth=0.6)
    ax.text(len(estudos) - 0.2, i, str(len(lista)), va="center", fontsize=7)

ax.set_xticks(range(len(estudos)))
ax.set_xticklabels(estudos, fontsize=6.5, rotation=90)
ax.xaxis.tick_top()
ax.set_yticks(range(len(limitacoes)))
ax.set_yticklabels(list(limitacoes.keys()), fontsize=7)
ax.invert_yaxis()
ax.set_xlim(-0.6, len(estudos) + 0.3)
ax.tick_params(length=0)
for lado in ["top", "right", "left", "bottom"]:
    ax.spines[lado].set_visible(False)
ax.text(len(estudos) - 0.2, -0.9, "Total", fontsize=7, ha="left", va="center")

plt.tight_layout()
plt.savefig("figura_qp3.pdf", bbox_inches="tight")
plt.show()