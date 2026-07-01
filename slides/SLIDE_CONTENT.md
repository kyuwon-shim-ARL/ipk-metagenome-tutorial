# Slide content — *Metagenome-based Understanding & Exploiting Resistance Genes for New Drug Targets*

**Purpose of this file:** ready-to-design slide content for a 90-min lecture + demonstration. Audience = **non-computational drug-discovery scientists**. This is *content only* — feed it to Claude design to generate the actual deck.

**Design rules used here:**
- **One claim per slide** (the bold KEY MESSAGE is the whole point of the slide).
- **Plain language** — no jargon without a one-line translation.
- **MANDATORY — every data/technical slide carries BOTH the concrete value AND a `▸ In plain words:` line** right next to it (e.g. "5,056/5,779 = 87.5%" → "most of the bug's parts don't exist in us"). The anchor figure `fig0_dataflow_IPO.png` bakes this in (yellow = the plain-words version of each box). Do not show a number or command without its plain-words twin.
- **Every slide names a FIGURE** — either a real asset in `figures/` or a `[PLACEHOLDER]` with a description + a suggested public source. Wire the real ones; generate/collect the placeholders.

**Suggested timing:** Slides 1–10 lecture (~35 min) · 11–18 live demo (~40 min) · 19–24 wrap + Q&A (~15 min).

---

## Slide 1 — Title
**KEY MESSAGE:** Turning the DNA of the microbial world into new antibacterial drugs.
- Session title, date/time (Thu Aug 27, 10:30–12:00), speakers (TBD), affiliation.
- Sub-line: *"A hands-on look for drug-discovery scientists — no coding required."*
- **FIGURE:** `[PLACEHOLDER: hero image]` — stylised soil/gut microbes morphing into a DNA helix and a pill. Source: generate, or a royalty-free microbiome image.

---

## Slide 2 — The problem, part 1
**KEY MESSAGE:** Drug-resistant bacteria already kill more people than HIV or malaria.
- ~1.27 million deaths in 2019 were **directly caused** by antibiotic resistance; ~4.95 million were linked to it.
- Worst-case projection: up to **10 million deaths a year by 2050**.
- **FIGURE:** `[PLACEHOLDER: big-number stat]` — "1.27M deaths / year" as bold typography, with a small world map. Source: GRAM/*Lancet* 2022 figures (make in design).

---

## Slide 3 — The problem, part 2
**KEY MESSAGE:** At the same time, the pipeline of new antibiotics has almost dried up.
- No genuinely new class of antibiotic for the hardest (Gram-negative) bacteria in decades.
- We keep re-finding the *same* molecules from the *same* few lab-growable soil bacteria.
- **FIGURE:** `[PLACEHOLDER: discovery timeline]` — timeline of antibiotic classes showing the "discovery void" after ~1987. Source: recreate the well-known "innovation gap" timeline.

---

## Slide 4 — What we actually need
**KEY MESSAGE:** Drug discovery needs three things at once: new molecules, new targets, and early warning about resistance.
- New **chemical matter** (compounds).
- New **molecular targets**.
- **Foresight**: know resistance is coming *before* it kills a program.
- **FIGURE:** `[PLACEHOLDER: 3-icon row]` — three simple icons (flask / bullseye / crystal ball). Source: generate.

---

## Slide 5 — Why culturing isn't enough
**KEY MESSAGE:** About 99% of bacteria have never been grown in a lab — so classical methods can't see them.
- Everything we know came from the ~1% that grows on a plate.
- The other 99% = "microbial dark matter" — untouched biology.
- **FIGURE:** `[PLACEHOLDER: 1% vs 99%]` — one petri dish lit up, a huge dark field of unseen microbes behind it. Source: generate.

---

## Slide 6 — The key idea
**KEY MESSAGE:** Metagenomics reads the DNA of *all* microbes in a sample at once — no growing required.
- Take soil / gut / ocean water → extract all DNA → sequence → rebuild genes on a computer.
- Plain-language definition of "metagenome": *the combined genome of a whole community.*
- **FIGURE:** `figures/fig_pipeline_funnel.png` `[PLACEHOLDER — build from the ASCII in the notebook Part 2]` — sample → reads → contigs → genes, branching into 3 outputs. Source: design from provided schematic.

---

## Slide 7 — One sample, three treasures
**KEY MESSAGE:** From a single metagenome you can pull resistance genes, new-drug blueprints, and new targets.
- **Resistance genes** (the resistome) → protect your program.
- **Biosynthetic gene clusters (BGCs)** → blueprints for new antibiotics.
- **Essential/novel genes** → new drug targets.
- **FIGURE:** `[PLACEHOLDER: 3-branch diagram]` — reuse the funnel's three branches, each with an icon. Source: design.

---

## Slide 8 — The resistome
**KEY MESSAGE:** The "resistome" is the complete catalogue of resistance genes in a community — including ones not yet in patients.
- Includes resistance hiding in harmless environmental bacteria.
- These genes can *jump* into pathogens later.
- **FIGURE:** `[PLACEHOLDER: gene-transfer cartoon]` — environmental bacterium passing a resistance gene to a pathogen. Source: generate.

---

## Slide 9 — Resistance is ancient
**KEY MESSAGE:** Antibiotic resistance existed long before we made antibiotics — it's everywhere in nature.
- Resistance genes were recovered from **30,000-year-old permafrost DNA**.
- Meaning: nature is a deep, permanent reservoir of resistance.
- **FIGURE:** `[PLACEHOLDER: permafrost core]` — ice core / ancient-DNA image. Source: royalty-free.

---

## Slide 10 — Why a drug hunter should care
**KEY MESSAGE:** The resistome does two jobs for you: it *warns* you and it *guides* you.
- **Warns:** is there already resistance against my drug class? → de-risk early.
- **Guides:** which targets have *little* resistance? → pick durable ones.
- **FIGURE:** `[PLACEHOLDER: shield + compass]` — two-panel: warning shield vs guiding compass. Source: generate.

---

## Slide 11 — Section divider: LIVE DEMO
**KEY MESSAGE:** Now let's actually find resistance genes in real data — live, in your browser.
- Everything from here runs in a free Google Colab notebook. No install. Nothing to break (results are pre-saved).
- **FIGURE:** `[PLACEHOLDER: Colab screenshot]` — the notebook title cell. Source: screenshot the delivered notebook.

---

## Slide 12 — The whole data flow, with our real numbers (HERO FIGURE)
**KEY MESSAGE:** One public proteome → two questions (what resists? / what's a selective target?) → concrete outputs — all in seconds.
- INPUT: 5,779 proteins (NCBI GCF_000240185.1). PROCESS: DIAMOND vs CARD / vs human. OUTPUT: 107 AMR genes (KPC-2…) / 87.5% no-human-homolog.
- **▸ In plain words:** *give the computer one superbug's parts list; it answers two questions — "what already resists our drugs?" and "which parts could we safely attack?" — in seconds.*
- **FIGURE:** `figures/fig0_dataflow_IPO.png` ✅ **REAL, HIGH-FIDELITY + PLAIN-LANGUAGE.** Input→Process→Output with actual accessions, commands, counts, gene names — and **every box has a yellow "In plain words" translation**. Anchor figure of the demo; reuse a simplified copy at Slide 6.

---

## Slide 13 — Our data
**KEY MESSAGE:** We use the real genome of a hospital superbug, *Klebsiella pneumoniae* — a WHO critical-priority pathogen.
- Public NCBI accession **GCF_000240185.1** (strain HS11286). 5,779 proteins.
- Small enough to run in seconds, real enough to matter.
- **FIGURE:** `[PLACEHOLDER: pathogen photo + NCBI badge]` — *K. pneumoniae* micrograph + "NCBI: GCF_000240185.1". Source: royalty-free micrograph.

---

## Slide 14 — Our reference
**KEY MESSAGE:** We match those proteins against CARD — an expert-curated encyclopedia of resistance genes.
- CARD = Comprehensive Antibiotic Resistance Database. Each entry: which drug, which mechanism.
- Fast aligner (DIAMOND) does the matching in under a second.
- **FIGURE:** `[PLACEHOLDER: CARD logo/screenshot]` — from card.mcmaster.ca. Source: website screenshot.

---

## Slide 15 — The result (headline figure)
**KEY MESSAGE:** In under one second we found 107 resistance genes across the drug classes that matter.
- Cephalosporins, penicillins, fluoroquinolones, carbapenems, aminoglycosides… all represented.
- **▸ In plain words:** *we scanned the bug's 5,779 parts and found 107 that are known "shields" against antibiotics — sorted by which drug they block.*
- **FIGURE:** `figures/fig1_resistome_by_class.png` ✅ **REAL — from our verified run.** Bar chart of hits per drug class.

---

## Slide 16 — The scary hit
**KEY MESSAGE:** This strain carries KPC-2 — an enzyme that destroys carbapenems, our last-resort antibiotics.
- KPC-2 = a *carbapenemase*. Plus ESBLs (CTX-M-14, TEM-1, SHV-11) that break cephalosporins.
- Translation for a program: a plain β-lactam here is in serious trouble.
- **FIGURE:** `[PLACEHOLDER: gene callout]` — zoom card highlighting "KPC-2 — carbapenemase" among the detected genes. Source: design (gene list is in the notebook output).

---

## Slide 17 — The mechanism story
**KEY MESSAGE:** The bug's #1 defence is pumping drugs back out — a problem for *many* chemotypes at once.
- Efflux dominates the mechanism count (by far), then reduced permeability, then enzymatic destruction.
- Translation: permeability/efflux is a whole-cell design challenge, not a one-drug fix.
- **FIGURE:** `figures/fig2_mechanisms.png` ✅ **REAL — from our verified run.** Mechanism breakdown bar chart.

---

## Slide 18 — So what? (the program decision)
**KEY MESSAGE:** Read this backwards: pick drug classes and targets where the bug has the *fewest* defences.
- Many hits against a class = crowded, risky. Few hits = opportunity.
- The resistome becomes a **selection filter** for durable drugs and targets.
- **⚠️ One honest caveat (put it on the slide):** *no resistance gene in the database ≠ resistance-proof* — bacteria can still evolve resistance de novo. A thin *known* resistome means *plausibly more durable*, not invincible.
- **FIGURE:** `[PLACEHOLDER: decision arrow]` — resistome chart → arrow → "prioritise low-resistance classes/targets". Source: design.

---

## Slide 19 — Bonus 1: new compounds
**KEY MESSAGE:** The same data can reveal brand-new antibiotics that nobody has ever made.
- Tools like **antiSMASH** find gene clusters (BGCs) that build molecules — including *unknown* ones.
- Real win from **true metagenomics**: **malacidins** (soil eDNA, 2018). *(Teixobactin/clovibactin are the sibling "grow-the-unculturable" route — do NOT call them metagenomic.)*
- **FIGURE:** `[PLACEHOLDER: antiSMASH result]` — a BGC diagram from an antiSMASH report. **Cannot be auto-generated headlessly — presenter uploads one public contig to antismash.secondarymetabolites.org and screenshots (recipe in notebook Part 4).**

---

## Slide 20 — Bonus 2: new targets (SHOWN ON REAL DATA)
**KEY MESSAGE:** ~87% of this superbug's proteins have **no human counterpart** — a huge selective target space, and the validated essential targets sit right in it.
- Method = **subtractive genomics** (a real, published approach): pathogen proteins − human homologs → selective pool; intersect with essential genes.
- Real result: **5,056 / 5,779 proteins have no human homolog.** FtsZ, MurA, LpxC, FabI, Alr, DdlB = all human-absent (selective). **GyrB has a human homolog** → explains gyrase-inhibitor toxicity risk.
- **▸ In plain words:** *most of the bug's parts don't exist in us — so hitting them is unlikely to hurt the patient. The parts it can't live without AND that we don't share are the ideal drug targets.*
- **FIGURE:** `figures/fig3_target_triage.png` ✅ **REAL — from our verified DIAMOND-vs-human run.** Donut (selectivity %) + validated-target selectivity bars.

---

## Slide 20b — "Is this a real pipeline?" (credibility)
**KEY MESSAGE:** Every step you just saw uses a field-standard tool — we assembled a fail-safe, demo-sized version of what real labs run.
- AMR detection → **CARD/RGI, AMRFinderPlus, AMR++**. BGC → **antiSMASH**. Targets → **subtractive genomics**. Assembly → **nf-core/mag, MGnify**.
- Two honest simplifications: DIAMOND-direct **proxies RGI** (same genes); target triage uses a **curated essential shortlist**, not a full DEG screen.
- **FIGURE:** `[PLACEHOLDER: standard-vs-demo table]` — two columns "field standard" vs "what we ran". Source: design from BACKGROUND.md §5b.

---

## Slide 21 — The one sentence
**KEY MESSAGE:** Sequence the microbial world → see what resists you, what it can build, and what it can't live without.
- This single line ties resistance genes → compounds → targets together.
- **FIGURE:** `[PLACEHOLDER: summary triptych]` — three linked panels (resist / build / need). Source: design.

---

## Slide 22 — What this means for you
**KEY MESSAGE:** You don't need to run these tools — you need to know they exist and what to ask for.
- Bring a sample question to a bioinformatician; you now know the vocabulary (resistome, BGC, CARD, MGnify, antiSMASH).
- The demo notebook is yours to keep and re-run.
- **FIGURE:** `[PLACEHOLDER: handshake / toolbox]` — biologist + computer, "ask the right question". Source: generate.

---

## Slide 23 — Resources (scan to run it yourself)
**KEY MESSAGE:** Everything shown today is free, public, and one click away.
- **▸ Run the whole demo now:** scan the QR (or open the link) → the notebook opens live in Google Colab, results already visible.
- Colab link: `https://colab.research.google.com/github/kyuwon-shim-ARL/ipk-metagenome-tutorial/blob/master/metagenome_AMR_drug_discovery_tutorial.ipynb`
- Source repo: `github.com/kyuwon-shim-ARL/ipk-metagenome-tutorial`
- Tools used: CARD (card.mcmaster.ca) · MGnify (ebi.ac.uk/metagenomics) · antiSMASH · NCBI · UniProt.
- **FIGURE:** `figures/colab_qr.png` ✅ **REAL QR** → opens the live Colab notebook. Place it large; add tool logos around it.

---

## Slide 24 — Thank you / references
**KEY MESSAGE:** Questions?
- Speaker contacts.
- Key references (small print): Murray *Lancet* 2022; D'Costa *Science* 2006 & *Nature* 2011; Alcock CARD *NAR* 2023; Blin antiSMASH *NAR* 2023; Hover malacidins *Nat Microbiol* 2018; Ling teixobactin *Nature* 2015; Shukla clovibactin *Cell* 2023.
- **FIGURE:** `[PLACEHOLDER: closing image]` — reuse hero. Source: slide 1.

---

### Figure asset inventory
| Slide | File | Status |
|---|---|---|
| 15 | `figures/fig1_resistome_by_class.png` | ✅ real, included |
| 17 | `figures/fig2_mechanisms.png` | ✅ real, included |
| 12 | `figures/fig0_dataflow_IPO.png` | ✅ real, high-fidelity IPO data-flow (anchor figure) |
| 23 | `figures/colab_qr.png` | ✅ real QR → live Colab notebook |
| 20 | `figures/fig3_target_triage.png` | ✅ real, included (subtractive-genomics result) |
| 6 | pipeline funnel | simplify from `fig0_dataflow_IPO.png` (drop the command detail) |
| 19 | antiSMASH result | ⚠️ presenter screenshots live (cannot be auto-generated headlessly) |
| 2,3,5,7–14,16,18,20b,21–23 | placeholders | descriptions above; generate or screenshot from named public sources |

**Note on numbers (verified 2026-07-01):** all statistics on "real" slides — 107 AMR genes, KPC-2, efflux-dominant, 5,779 proteins, **87.5% no-human-homolog selectivity pool** — come from a **verified run** and reproduce in the notebook. Background epidemiology (1.27M deaths ✓, 10M/2050 = **modelled projection**) confirmed against primary sources; keep the "projection" caveat on slide 2.
