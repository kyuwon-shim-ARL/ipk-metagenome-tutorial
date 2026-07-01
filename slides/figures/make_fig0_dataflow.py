import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# palette
C_IN="#2c3e50"; C_PROC="#2980b9"; C_OUT1="#c0392b"; C_OUT2="#27ae60"; C_TEASE="#8e44ad"
GREY="#7f8c8d"; BG="#f7f9fb"

fig, ax = plt.subplots(figsize=(15, 9.4))
ax.set_xlim(0, 15); ax.set_ylim(0, 9.4); ax.axis("off")
fig.patch.set_facecolor("white")
ax.text(7.5, 9.15, "Metagenome → resistance genes → drug-target strategy: our real data flow",
        ha="center", fontsize=17, fontweight="bold", color="#2c3e50")

def box(x, y, w, h, fc, title, lines, tcolor="white", fs=10, mono=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                 linewidth=0, facecolor=fc, zorder=2))
    ax.text(x+w/2, y+h-0.34, title, ha="center", va="top", color=tcolor,
            fontsize=fs+1.5, fontweight="bold", zorder=3)
    fam = "monospace" if mono else "sans-serif"
    ax.text(x+0.22, y+h-0.82, lines, ha="left", va="top", color=tcolor,
            fontsize=fs, family=fam, zorder=3, linespacing=1.45)

def arrow(x1, y1, x2, y2, color=GREY):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=22,
                 linewidth=2.6, color=color, zorder=1))

# ---- column headers ----
for cx, lab in [(2.4,"INPUT"), (7.5,"PROCESS"), (12.65,"OUTPUT")]:
    ax.text(cx, 8.55, lab, ha="center", fontsize=15, fontweight="bold", color="#34495e")
    ax.text(cx, 8.28, {"INPUT":"public sequence","PROCESS":"one fast aligner, two references",
                       "OUTPUT":"a drug-program decision"}[lab], ha="center", fontsize=9.5, color=GREY, style="italic")

ax.text(7.5, 0.35, "Same 5,779 proteins → two questions.  Aligner: DIAMOND v2.1.9.  All data public (NCBI · CARD · UniProt).  Runtime < 2 s each.  Verified run 2026-07-01.",
        ha="center", fontsize=9.2, color="#34495e",
        bbox=dict(boxstyle="round,pad=0.5", fc=BG, ec="#dfe6ec"))

# ---- INPUT (shared) ----
box(0.4, 4.15, 4.0, 2.7, C_IN, "Real pathogen proteome",
    "NCBI  GCF_000240185.1\nKlebsiella pneumoniae HS11286\n(WHO critical-priority)\n\n5,779 predicted proteins (FASTA)\n\ne.g.  >YP_005225116.1\n      cell division protein FtsZ", fs=9.4, mono=False)

# ---- PROCESS track 1 (resistome) ----
box(5.5, 5.55, 4.0, 2.35, C_PROC, "① Resistome: proteins vs CARD",
    "diamond blastp\n  -d CARD (prot. homolog)\n  --id 40 --query-cover 70\n  --evalue 1e-10\n\nCARD = curated AMR DB (ARO)", fs=9.4)
# ---- PROCESS track 2 (targets) ----
box(5.5, 2.85, 4.0, 2.35, C_PROC, "② Targets: proteins vs human",
    "diamond blastp\n  -d Human proteome\n  (UniProt 20,416 rev.)\n  --evalue 1e-5\n\nno hit = no human counterpart", fs=9.4)

# ---- OUTPUT track 1 ----
box(10.6, 5.55, 4.1, 2.35, C_OUT1, "Resistome profile  (107 genes)",
    "KPC-2 (carbapenemase!),\nCTX-M-14 / TEM-1 (ESBL), FosA6\n\nTop class: cephalosporin 41 ·\n β-lactam 39 · fluoroquinolone 38\nMechanism: efflux 71 (dominant)\n\n⇒ avoid plain β-lactam here", fs=9.2)
# ---- OUTPUT track 2 ----
box(10.6, 2.85, 4.1, 2.35, C_OUT2, "Selective targets  (subtractive)",
    "5,056 / 5,779 = 87.5% NO\n human homolog\n\nFtsZ·MurA·LpxC·FabI·Alr·DdlB\n = human-absent ✓ (selective)\nGyrB = has human homolog ✗\n\n⇒ prioritise selective essentials", fs=9.2)

# ---- teaser track 3 ----
box(0.4, 0.95, 4.0, 1.5, C_TEASE, "(teaser) metagenomic contigs",
    "assembled DNA → antiSMASH", fs=9.4)
box(5.5, 0.95, 4.0, 1.5, C_TEASE, "BGC mining",
    "antiSMASH web (NRPS/PKS/RiPP…)", fs=9.4)
box(10.6, 0.95, 4.1, 1.5, C_TEASE, "NEW-compound leads",
    "novel BGCs = candidate antibiotics\n(malacidins, real eDNA example)", fs=9.0)

# ---- arrows ----
arrow(4.45, 6.4, 5.45, 6.7, C_PROC)     # input -> proc1
arrow(4.45, 4.7, 5.45, 4.0, C_PROC)     # input -> proc2
arrow(9.55, 6.72, 10.55, 6.72, C_OUT1)  # proc1 -> out1
arrow(9.55, 4.02, 10.55, 4.02, C_OUT2)  # proc2 -> out2
arrow(4.45, 1.7, 5.45, 1.7, C_TEASE)
arrow(9.55, 1.7, 10.55, 1.7, C_TEASE)

plt.savefig("/home/kyuwon/projects/ipk-metagenome-tutorial/slides/figures/fig0_dataflow_IPO.png",
            dpi=200, bbox_inches="tight", facecolor="white")
print("saved fig0_dataflow_IPO.png")
