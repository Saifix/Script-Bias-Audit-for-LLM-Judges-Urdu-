# Full paper

This paper is written in the format of the base paper: Fu & Liu, "How Reliable is Multilingual LLM-as-a-Judge?",
Findings of EMNLP 2025. A copy of the base paper is in `docs/references/`. Both use the official ACL two-column
template and the same section structure, so the two papers can be read side by side.

| Base paper | This paper |
|---|---|
| 1 Introduction (Fig. 1 example, Fig. 2 prompt) | 1 Introduction (Fig. 1 example, Fig. 2 prompt) |
| 2 Preliminary: 2.1 LLM-as-a-Judge, 2.2 Multilingual LLM-as-a-Judge | 2.1 LLM-as-a-Judge, 2.2 Script-Variant LLM-as-a-Judge |
| 3 Experiment Setup: Models, Tasks and Datasets (Table 1), Prompts, Evaluation Metrics | same four subsections |
| 4 How does … perform? 4.1 Main Result (Table 2), 4.2 Consistency Result (Table 3) | same |
| 5 What factors cause inconsistency? Languages, task, prompt (Table 4), scale (Fig. 5) | scripts (Fig. 5), understanding, prompt (Table 4), scale (Fig. 6), familiarity (Fig. 7, Table 5) |
| 6 How to choose a Judge in the wild? (ensemble, Table 5) | same (judge panel, Table 6) |
| 7 Related Work, 8 Conclusion, 9 Limitation, 10 Acknowledgement, Appendix A | same; Appendix A.1 is a point-by-point comparison with the base paper |

The table and figure numbers differ slightly between the two papers because ours has one extra subsection (5.5).

## Files

- `main.tex`: the paper.
- `references.bib`: every entry checked against its source.
- `acl.sty`, `acl_natbib.bst`: official ACL style files, from <https://github.com/acl-org/acl-style-files>.
- `figures/`: PDF figures, plus PNG copies.

## Build

**On Overleaf:**

1. Upload this folder, or the zip of it.
2. Set the compiler to **pdfLaTeX**.
3. Compile `main.tex`.

**Locally (TeX Live or MiKTeX):**

```sh
pdflatex main && bibtex main && pdflatex main && pdflatex main
```

The compiler writes `main.pdf`. The repo keeps it as
`Group10_How_Reliable_is_LLM-as-a-Judge_Across_Scripts.pdf`, so rename it after building.

## Regenerate the figures

The figures are drawn from the saved result files:

```sh
python paper/analysis/make_paper_figures.py
```
