# 03 Heart Disease Comorbidity Scoring (Doc2Vec)

*Neural Networks and Learning Systems, Fall 2023. Stage 3 of 3 in the
[Doc2Vec & SNOMED CT journey](../README.md). With thanks to Dr. Igor Aizenberg
for his mentoring.*

**Question:** if a patient already has one heart disease, how likely are they to
develop another? This project answers it with a similarity percentage between
0 and 100 for any pair of heart-disease concepts.

*The scripts here are consolidated, representative versions of the original
course code.*

## How it works

1. **Start from Stage 2.** Load the Doc2Vec model trained on SNOMED CT
   descriptions. Doc2Vec is a shallow neural network that learns a vector for
   each piece of text.
2. **Fine-tune on heart disease** (`01_finetune_heart_model.py`). Continue
   training on filtered SNOMED descriptions of the parent–child heart diseases,
   then on heart-disease PubMed abstracts. A commented outline in the script
   shows the hierarchy-tagged step, where each concept is trained together with
   its parents and children under one tag.
3. **Score pairs** (`02_score_heart_disease_pairs.py`). For two concept IDs,
   infer a vector for each and print three raw similarity scores: spatial
   cosine similarity, rescaled cosine similarity, and Pearson correlation.

## Validation (outline only)

Scores were checked against a hand-built ground truth of parent–child
relationships among 100 heart diseases (4,950 unique pairs).

Raw scores from the three measures sit on different ranges (the halved spatial
cosine runs from −0.5 to 0.5), so before the cutoffs were applied each measure
was normalized across all scored pairs: the scores were modeled as a normal
distribution centered on the median, spanning the lowest to the highest
predicted value, and mapped to 0–1 with the normal CDF (shown here as 0–100).
The 66% and 75% thresholds apply to these normalized scores.

```
Load ground-truth parent-child pairs
Load predicted pairs with their normalized similarity scores
For each predicted pair:
    normalized score < 66%    -> discard
    66% to 75%                -> "Similar"
    normalized score > 75%    -> "Strong similarity"
For each retained pair:
    in ground truth           -> true positive
    otherwise                 -> false positive
Precision = true positives / (true positives + false positives)
```

Spatial cosine gave the best results, reaching **81% precision**: of the pairs
it flagged, 81% were true parent–child relationships. The comparison code is
not included in this repository.
### Parent prediction (top 3)

Given 3 child diseases, the model ranked its 3 most likely parents. An actual
parent appeared in that list **67%** of the time.

| Measure | Result |
|---|---|
| First-order parent–child precision (spatial cosine) | 81% |
| True parent in top-3 ranked list, given 3 children | 67% |

The parent-prediction code is not included in this repository.
## Data (not included)

SNOMED CT is licensed; place the RF2 Snapshot files in `data/`. The filtered
descriptions and the heart-disease abstracts are built the same way as in
Stage 2.

## Run

From the repository root:

```
python 03_heart_comorbidity_nn/01_finetune_heart_model.py
python 03_heart_comorbidity_nn/02_score_heart_disease_pairs.py   # enter two concept IDs
```

Optional environment variables: `SNOMED_DIR`, `D2V_BASE_MODEL`, `D2V_MODEL`,
`FILTERED_DESCRIPTIONS`, `HEART_ABSTRACTS`. Defaults are listed at the top of
each script.

## Notes

This was an exploratory course project. The results are encouraging but would
need validation in a professional setting.
