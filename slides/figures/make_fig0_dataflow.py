import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

C_IN="#2c3e50"; C_PROC="#2980b9"; C_OUT1="#c0392b"; C_OUT2="#27ae60"; C_TEASE="#8e44ad"
GREY="#7f8c8d"; BG="#f7f9fb"; PLAIN="#ffe9a8"  # plain-words highlight color

fig, ax = plt.subplots(figsize=(15.5, 10.6))
ax.set_xlim(0, 15.5); ax.set_ylim(0, 10.6); ax.axis("off")
fig.patch.set_facecolor("white")

ax.text(7.75, 10.3, "Metagenome → resistance genes → drug-target strategy: our real data flow",
        ha="center", fontsize=17, fontweight="bold", color="#2c3e50")

def box(x, y, w, h, fc, title, tech, plain, fs=9.4):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                 linewidth=0, facecolor=fc, zorder=2))
    ax.text(x+w/2, y+h-0.32, title, ha="center", va="top", color="white",
            fontsize=fs+1.5, fontweight="bold", zorder=3)
    ax.text(x+0.22, y+h-0.80, tech, ha="left", va="top", color="white",
            fontsize=fs, zorder=3, linespacing=1.4)
    # plain-language strip at the bottom of the box
    ax.text(x+w/2, y+0.30, plain, ha="center", va="center", color="#1c2833",
            fontsize=fs-0.4, style="italic", fontweight="bold", zorder=4,
            bbox=dict(boxstyle="round,pad=0.28", fc=PLAIN, ec="none"))

def arrow(x1, y1, x2, y2, color=GREY):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=22,
                 linewidth=2.6, color=color, zorder=1))

# column headers
for cx, lab, sub in [(2.45,"INPUT","public sequence"),
                     (7.75,"PROCESS","one fast aligner, two references"),
                     (13.0,"OUTPUT","a drug-program decision")]:
    ax.text(cx, 9.75, lab, ha="center", fontsize=15, fontweight="bold", color="#34495e")
    ax.text(cx, 9.48, sub, ha="center", fontsize=9.5, color=GREY, style="italic")

ax.text(7.75, 0.35, "Yellow = the same thing said in plain words.   Same 5,779 proteins → two questions.   "
        "DIAMOND v2.1.9 · public data (NCBI · CARD · UniProt) · < 2 s each · verified 2026-07-01.",
        ha="center", fontsize=9.2, color="#34495e",
        bbox=dict(boxstyle="round,pad=0.5", fc=BG, ec="#dfe6ec"))

# INPUT (shared, spans both tracks)
box(0.4, 4.35, 4.15, 4.55, C_IN, "Real pathogen proteome",
    "NCBI  GCF_000240185.1\nKlebsiella pneumoniae HS11286\n(WHO critical-priority superbug)\n\n"
    "5,779 predicted proteins (FASTA)\ne.g. >YP_005225116.1  FtsZ",
    "In plain words: the full parts-list\nof one hospital superbug")

# PROCESS 1 + OUTPUT 1  (resistome track)
box(5.55, 6.55, 4.15, 2.55, C_PROC, "① Resistome: proteins vs CARD",
    "diamond blastp\n  -d CARD  --id 40\n  --query-cover 70  --evalue 1e-10",
    "In plain words: check each part against\na catalog of known resistance genes")
box(10.85, 6.55, 4.25, 2.55, C_OUT1, "Resistome profile — 107 genes",
    "KPC-2 (carbapenemase!), CTX-M-14 /\nTEM-1 (ESBL). cephalosporin 41,\nefflux 71 (top mechanism)",
    "In plain words: this bug already beats\nthese drug families → don't pick them")

# PROCESS 2 + OUTPUT 2  (target track)
box(5.55, 3.55, 4.15, 2.55, C_PROC, "② Targets: proteins vs human",
    "diamond blastp\n  -d Human proteome\n  (UniProt 20,416)  --evalue 1e-5",
    "In plain words: see which parts\nalso exist in humans")
box(10.85, 3.55, 4.25, 2.55, C_OUT2, "Selective targets (subtractive)",
    "5,056 / 5,779 = 87.5% NO human match.\nFtsZ·MurA·LpxC·FabI·Alr·DdlB absent ✓\nGyrB has a human match ✗",
    "In plain words: most parts aren't in us →\nsafe to hit; the essential ones = best targets")

# teaser track
box(0.4, 1.05, 4.15, 1.95, C_TEASE, "(teaser) metagenomic contigs",
    "assembled community DNA",
    "In plain words: raw DNA from a\nwhole microbial community")
box(5.55, 1.05, 4.15, 1.95, C_TEASE, "BGC mining — antiSMASH",
    "finds gene clusters that\nbuild molecules",
    "In plain words: spot the gene\n'recipes' for antibiotics")
box(10.85, 1.05, 4.25, 1.95, C_TEASE, "NEW-compound leads",
    "novel clusters = candidate drugs\n(malacidins, real eDNA)",
    "In plain words: blueprints for\nbrand-new antibiotics")

# arrows
arrow(4.6, 7.8, 5.5, 7.8, C_PROC)
arrow(4.6, 4.8, 5.5, 4.8, C_PROC)
arrow(9.75, 7.8, 10.8, 7.8, C_OUT1)
arrow(9.75, 4.8, 10.8, 4.8, C_OUT2)
arrow(4.6, 2.0, 5.5, 2.0, C_TEASE)
arrow(9.75, 2.0, 10.8, 2.0, C_TEASE)

plt.savefig("/home/kyuwon/projects/ipk-metagenome-tutorial/slides/figures/fig0_dataflow_IPO.png",
            dpi=200, bbox_inches="tight", facecolor="white")
print("saved fig0_dataflow_IPO.png (with plain-language layer)")
