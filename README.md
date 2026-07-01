# Metagenome AMR Drug-Discovery Tutorial — team handoff

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kyuwon-shim-ARL/ipk-metagenome-tutorial/blob/master/metagenome_AMR_drug_discovery_tutorial.ipynb)

**▶ One-click demo:** click the badge — the notebook opens live in Google Colab. `Runtime → Run all` executes it (~9 s of downloads); **outputs are pre-saved in the committed notebook, so it also renders results without running.**

**Session:** "Metagenome-based Understanding & Exploiting Resistance Genes for New Drug Targets"
**When:** Thu Aug 27, 10:30–12:00 (90 min) · **Audience:** non-computational drug-discovery scientists
**Status:** ✅ **BASELINE — verified, runnable.** Use this as the starting point; branch off `baseline-v0.1`.

---

## TL;DR for whoever picks this up
1. The **demo works end-to-end and is verified** (real NCBI data → 107 resistance genes in <1 s). Don't rebuild it — extend it.
2. The demo is **fail-safe for the live session** (checkpoints + embedded results). **Don't remove the fallback** in §3.4 of the notebook — it's what guarantees the figures render if wifi dies on stage.
3. Slides are **content-only** (one claim per slide) meant to be fed to *Claude design*. Two figures are real; the rest are marked `[PLACEHOLDER]`.

## What's in here
| File | What it is | State |
|---|---|---|
| `metagenome_AMR_drug_discovery_tutorial.ipynb` | The Colab demo (lecture + live AMR demo) | ✅ verified run |
| `slides/SLIDE_CONTENT.md` | 24 slides, 1 claim each, plain language, figure placeholders | ✅ draft, ready to design |
| `slides/figures/fig1_resistome_by_class.png` | Real resistome bar chart (107 hits) | ✅ real asset |
| `slides/figures/fig2_mechanisms.png` | Real mechanism breakdown | ✅ real asset |
| `slides/figures/real_resistome_hits.csv` | The 107 annotated hits (source of both figures) | ✅ real data |
| `metagenome_tutorial_slides.zip` | Zipped slide package (what was emailed) | regenerate from `slides/` if needed |

## The verified result (the baseline claim)
- **Input:** NCBI `GCF_000240185.1` = *Klebsiella pneumoniae* HS11286 (WHO critical-priority pathogen), 5,779 proteins.
- **Method:** DIAMOND `v2.1.9` `blastp` vs **CARD** (protein homolog model), thresholds: e-value ≤1e-10, identity ≥40%, query-cover ≥70%.
- **Output:** **107 resistance-gene hits** in ~0.5 s. Headline genes: **KPC-2** (carbapenemase), **CTX-M-14 / TEM-1 / SHV-11** (ESBLs), **FosA6**, aminoglycoside-modifying enzymes. Dominant mechanism: **efflux** (71 hits).
- **Reproducible:** run the notebook top-to-bottom on Colab. Same numbers.

## How to run
0. **Easiest — one click:** open the live Colab link (or scan `slides/figures/colab_qr.png`):
   `https://colab.research.google.com/github/kyuwon-shim-ARL/ipk-metagenome-tutorial/blob/master/metagenome_AMR_drug_discovery_tutorial.ipynb`
   Outputs are pre-saved, so results show immediately; `Runtime → Run all` re-runs live (~9 s).
1. Or open the notebook in Google Colab (Ubuntu runtime, no GPU needed).
2. Run cells top to bottom. Heavy steps checkpoint; re-running is instant.
3. To persist across a disconnect, set `USE_DRIVE = True` in cell 2b.
4. Offline / download failure → §3.4 auto-loads the embedded real results. The demo still completes.

## Pinned parameters (do not bump without re-verifying)
`DIAMOND_VER = v2.1.9` · `NCBI_ACC = GCF_000240185.1` · CARD = `latest` bundle · search thresholds above.

## Done in v0.2 (2026-07-01, `/cc` upgrade cycle — tickets T1–T8)
- [x] **T2/T5.5** real **target triage** (subtractive genomics): DIAMOND vs human proteome → 5,056/5,779 = 87.5% no-human-homolog; validated targets FtsZ/MurA/LpxC/FabI/Alr/DdlB human-absent, GyrB not. Real `fig3`.
- [x] **T4** resistome caveat ("DB absence ≠ resistance-proof") in notebook Part 5 + slide 18.
- [x] **T5** literature accuracy fixes (verified): teixobactin/clovibactin = uncultured-isolate not metagenomic; O'Neill = modelled projection; "not yet cultured"; AMRFinderPlus 2021.
- [x] **T8** standard-pipeline positioning table (notebook Part 2 + BACKGROUND §5b + slide 20b).
- [x] **T1** real-metagenome pathway documented (MGnify `MGYS00006862` recipe; isolate stays the fail-safe pre-run backbone).
- [x] **T6** re-verified: notebook regenerated, new cell executes, embedded fallback intact.

## Open tasks (good next steps)
- [ ] Fill in **lecturer / demonstrator names** (notebook Part 6 + slide 1). *Organizers asked for this.*
- [ ] **T3** — capture a real **antiSMASH** screenshot (slide 19) by uploading one public contig to antismash.secondarymetabolites.org. *(Cannot be automated headlessly — presenter action.)*
- [ ] Build the **pipeline-funnel figure** (slide 6) from the ASCII in notebook Part 2.
- [ ] Generate the deck from `SLIDE_CONTENT.md` via Claude design; drop real figures into slides 15/17/20.
- [ ] (Optional) Run the MGnify `MGYS00006862` metagenome live as "Act 2" if a small analysis is picked.

## Guardrails (don't break these)
- Keep the **embedded fallback** in notebook §3.4. It is the reason the live demo can't fail.
- Keep the audience non-computational: **concept-first, code pre-run, zero-install.** Don't add conda to the main path (RGI stays optional).
- Numbers on "real" slides must trace to the CSV / a re-run — don't hand-edit figures.

## Provenance
Baseline built and verified 2026-07-01. Pipeline: NCBI + CARD + DIAMOND, all public. Emailed to kyuwon.shim@ip-korea.org.
