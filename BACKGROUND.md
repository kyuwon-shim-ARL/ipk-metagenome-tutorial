# Background research dossier

**Scope:** the domain grounding behind the tutorial — the "why," the science, the tool landscape, and the citations. This is the reference layer; the notebook and slides draw from it. Written for a teammate who needs to *understand and defend* the content, not just present it.

> **Verification status (read first).** The scientific narrative below is standard, well-established material. **Numbers and success-story details should be re-checked against the primary sources cited** before they go on a printed slide. Each claim is tagged: ✅ high-confidence / ⚠️ verify-before-print. The *demo* results (107 genes, KPC-2, etc.) are separately verified and reproducible — see `README.md`.

---

## 1. The problem — why antibacterial discovery is in crisis

**AMR burden.**
- ⚠️ ~**1.27 million deaths** *directly attributable* to bacterial AMR in 2019, and ~**4.95 million** *associated* with it (GRAM study, Murray et al., *Lancet* 2022). Rivals/exceeds HIV + malaria combined.
- ⚠️ Worst-case projection of up to **10 million deaths/year by 2050** (O'Neill AMR Review, 2016). **Verified as a *modelled worst-case projection*, not an observed estimate** — and formally critiqued as methodologically opaque (Laxminarayan et al., *PLoS Med* 2016, doi:10.1371/journal.pmed.1002184). Present it as "a widely-cited projection," never as a measured fact.

**Discovery gap.**
- ✅ No structurally novel antibiotic **class** effective against Gram-negative pathogens has reached the clinic in decades (the "discovery void" after the late 1980s).
- ✅ The classical "Waksman platform" (screening culturable soil actinomycetes) is exhausted — it keeps **rediscovering known scaffolds**.
- ✅ Commercial failure: antibiotics are held in reserve, so they don't sell; most large pharma exited the space.

**Framing for a drug-discovery audience:** the field needs (a) new chemical matter, (b) new molecular targets, (c) foresight about resistance. Metagenomics speaks to all three.

## 2. Why metagenomics

- ✅ The **great plate-count anomaly**: the large majority of environmental microbes do not grow under standard lab conditions — commonly summarised as "~99% unculturable" ("microbial dark matter"). *The exact fraction varies by environment; use "the vast majority" if pressed.*
- ✅ **Metagenomics** = sequence the total DNA of a community directly from a sample (soil, gut, ocean, wastewater); reconstruct genes/genomes computationally. No culturing required.
- ✅ Unlocks the biosynthetic and functional diversity of the unculturable majority — the largest untapped reservoir for antibacterial chemistry and target biology.

## 3. The resistome

- ✅ **Resistome** = the complete set of antibiotic-resistance genes (ARGs) in a community, including "silent" resistance in non-pathogens that can later transfer to pathogens (D'Costa et al., *Science* 2006).
- ✅ **Resistance is ancient:** functional ARGs recovered from ~**30,000-year-old permafrost** DNA (D'Costa et al., *Nature* 2011) — resistance predates clinical antibiotic use; nature is a permanent reservoir.
- ✅ Two uses for a drug hunter: **(warn)** detect pre-existing resistance to a candidate class early; **(guide)** prioritise targets/classes with a *thin* resistome (durable).

## 4. Three ways metagenomics feeds discovery (with success stories)

**(a) Resistance genes → surveillance & mechanism.**
- Annotate metagenomic proteins against a curated ARG database (CARD) → quantified resistance inventory. *This is the notebook's live demo.*

**(b) Biosynthetic gene clusters (BGCs) → new compounds.**
- ✅ Antibiotics are encoded by physically clustered genes (BGCs); tools find these directly in metagenomic contigs, including clusters with no known product (candidate novel compounds).
- ✅ **Malacidins** — a new calcium-dependent antibiotic class discovered by **sequencing soil eDNA directly (culture-independent = true metagenomic)** (Hover et al., *Nat. Microbiol.* 2018). **Use THIS one for the "metagenome → new compound" claim.**
- ⚠️ **PRECISION (verified — do not get this wrong on stage):** **Teixobactin** (Ling 2015) and **clovibactin** (Shukla 2023) are **NOT metagenomic discoveries.** They come from **cultivating previously-uncultured bacteria** (iChip / NovoBiotic), then purifying the compound from that culture. They hit lipid II with very low resistance-evolution potential, but must be framed as a **sibling "uncultured-isolate" strategy** — not eDNA metagenomics. Do **not** lump them with malacidins.

**(c) Essential / novel pathways → new targets.**
- ✅ Reconstructed genomes (MAGs) expose enzymes/pathways — including ones absent in humans — that can be prioritised as selective, druggable targets beyond the classic PBP/gyrase/ribosome set.

## 5. Tool & database landscape

| Tool | Role | Notes | Ref |
|---|---|---|---|
| **CARD + RGI** | ARG reference DB + official annotation tool | Curated; Perfect/Strict/Loose cut-offs; drug-class + mechanism ontology (ARO). Champion of the demo (via DIAMOND). | Alcock et al., *NAR* 2023 |
| **AMRFinderPlus** (NCBI) | ARG + point-mutation detection | bioconda; NCBI-curated; common alternative to RGI. | Feldgarden et al., *Sci. Rep.* 2021 |
| **ResFinder** (CGE) | ARG detection (acquired genes) | Web + CLI; clinical focus. | — |
| **DIAMOND** | fast protein aligner | Single static binary (no conda) — why we chose it for a fail-safe live demo. | Buchfink et al., *Nat. Methods* 2021 |
| **MGnify** (EMBL-EBI) | public metagenome assemblies + annotations + REST API | Source of real metagenomic protein sets. | Richardson et al., *NAR* 2023 |
| **NCBI** (SRA / assemblies) | raw reads + annotated genomes | Source of the demo proteome. | — |
| **antiSMASH** | BGC mining | Web server + CLI; classifies BGCs, flags novel clusters. | Blin et al., *NAR* 2023 (v7) |
| BiG-SLiCE / DeepBGC | large-scale / ML BGC analysis | mentioned as scale-up options. | — |
| MEGAHIT / Prodigal / MetaBAT2 | assembly / gene-calling / binning | conceptual pipeline stages (not run live). | — |

## 5b. Is our demo a "real" pipeline? (standard-pipeline positioning)

**Verified honest answer: every stage uses a field-standard/champion tool; the specific assembly is our fail-safe, demo-sized version — not a single branded pipeline.**

| Stage | Named field standards | What the demo runs | Simplification? |
|---|---|---|---|
| Assembly → gene calling | **nf-core/mag**, MetaWRAP, ATLAS, MGnify pipeline (MEGAHIT + Prodigal) | starts from predicted proteins | (conceptual only) |
| AMR gene detection | **CARD/RGI**, **AMRFinderPlus**, ABRicate, **AMR++**, hAMRonization | DIAMOND vs CARD protein FASTA | ⚠️ DIAMOND-direct is a **proxy for RGI** (same genes; RGI adds curated Perfect/Strict/Loose cut-offs) |
| BGC / new compounds | **antiSMASH** (+ BiG-SLiCE, DeepBGC) | antiSMASH web | none |
| Target identification | **subtractive genomics** (host-homology subtraction + DEG essentiality + druggability) | DIAMOND vs human proteome + curated essential-target shortlist | ⚠️ essentiality is a **curated shortlist**, not a full DEG-database screen |

**Reviewer-proof statement:** *"We compose individually-standard tools (CARD, DIAMOND, antiSMASH, subtractive genomics) into a fail-safe teaching pipeline. Two stages are deliberately simplified for a 90-min non-computational demo — DIAMOND-direct proxies RGI, and target triage uses a curated essential shortlist — both flagged in-line."* This is defensible; it is not an overclaim of novelty.

## 6. Public data sources for the demo
- **Demo proteome used:** NCBI `GCF_000240185.1` — *Klebsiella pneumoniae* HS11286 (real MDR isolate). Small, reproducible, resistome-rich.
- **For a truly metagenomic run:** MGnify studies (human gut / wastewater are resistome-rich) → download predicted proteins via the MGnify API, or assemble SRA reads with MEGAHIT + call genes with Prodigal.
- **CARD database:** `https://card.mcmaster.ca/latest/data` (versioned bundle; includes the protein FASTA + the ARO category index used for drug-class/mechanism annotation).

## 7. References (verify DOIs against publisher before print)
1. Murray CJL et al. Global burden of bacterial AMR in 2019. *Lancet* 2022. doi:10.1016/S0140-6736(21)02724-0
2. O'Neill J. Tackling Drug-Resistant Infections Globally (AMR Review), 2016.
3. D'Costa VM et al. Sampling the antibiotic resistome. *Science* 2006. doi:10.1126/science.1120800
4. D'Costa VM et al. Antibiotic resistance is ancient. *Nature* 2011. doi:10.1038/nature10388
5. Alcock BP et al. CARD 2023. *Nucleic Acids Res.* 2023. doi:10.1093/nar/gkac920
6. Feldgarden M et al. AMRFinderPlus & the Reference Gene Catalog. *Sci. Rep.* 2021. doi:10.1038/s41598-021-91456-0
7. Richardson L et al. MGnify: the microbiome sequence data analysis resource in 2023. *NAR* 2023. doi:10.1093/nar/gkac1080
8. Blin K et al. antiSMASH 7.0. *NAR* 2023. doi:10.1093/nar/gkad344
9. Hover BM et al. Culture-independent discovery of the malacidins. *Nat. Microbiol.* 2018. doi:10.1038/s41564-018-0110-1
10. Ling LL et al. A new antibiotic kills pathogens without detectable resistance (teixobactin). *Nature* 2015. doi:10.1038/nature14098
11. Shukla R et al. An antibiotic from an uncultured bacterium binds to an immutable target (clovibactin). *Cell* 2023. doi:10.1016/j.cell.2023.07.038
12. Buchfink B et al. Sensitive protein alignments at tree-of-life scale using DIAMOND. *Nat. Methods* 2021. doi:10.1038/s41592-021-01101-x
13. Crofts TS, Gasparrini AJ, Dantas G. Next-generation approaches to understand and combat the antibiotic resistome. *Nat. Rev. Microbiol.* 2017. doi:10.1038/nrmicro.2017.28

## 8. Provenance & honesty note
Compiled 2026-07-01 as grounding for the tutorial, then **hardened by a dedicated literature-verification pass (2026-07-01):** all 13 core citations checked against primary sources — **every DOI, author, and year confirmed correct.** Two substantive corrections were applied and propagated to the notebook + slides: (1) teixobactin/clovibactin are **uncultured-isolate** discoveries, not metagenomic; (2) the O'Neill 10M/2050 figure is a **modelled projection** (Laxminarayan 2016 critique). Full verification log: `.lit_verification.md` (untracked working file). Remaining ⚠️ tags are wording-precision reminders, not factual doubts. Numbers from the demo pipeline (107 AMR genes, 87.5% selectivity pool, target list) are separately reproducible via the notebook.
