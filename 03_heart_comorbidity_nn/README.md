# 03 — Heart Disease Comorbidity Scoring (Doc2Vec)

*Final course project, Neural Networks, [semester year]. Stage 3 of 3 in the
[Doc2Vec & SNOMED CT honors journey](../README.md).*

**Question:** if a patient already has one heart disease, how likely are they to
develop another? This project answers it with a similarity percentage between
0 and 100 for any pair of heart-disease concepts.

[Include only if the scripts are reconstructions: *The scripts in `src/` are
representative reconstructions of the original course code, which no longer
exists in this form.*]

## How it works
Start from Stage 2. Load the Doc2Vec model trained on SNOMED CT descriptions.
Fine-tune on heart disease (01). Continue training on filtered SNOMED descriptions of the parent–child heart diseases, then on heart-disease PubMed abstracts. A commented outline in the script shows the hierarchy-tagged step, where each concept is trained together with its parents and children.
Score pairs (02). For two concept IDs, infer a vector for each and print three similarity scores on a 0–100 scale: spatial cosine, rescaled cosine, and Pearson. Spatial cosine gave the best results on the benchmark.

## Validation (outline only)

Scores were checked against a hand-built ground truth of parent–child
relationships among 100 heart diseases (4,950 unique pairs):

```
Load ground-truth parent-child pairs
Load predicted pairs with their cosine and Pearson scores
For each predicted pair:
    score < 66%           -> discard
    66% to 75%            -> "Similar"
    score > 75%           -> "Strong similarity"
For each retained pair:
    in ground truth       -> true positive
    otherwise             -> false positive
Precision = true positives / (true positives + false positives)
```

On this benchmark the cosine score reached **81% precision**: of the pairs it
rated at 66% or above, 81% were true parent–child relationships. The comparison
code is not included in this repository.

## Data (not included)

SNOMED CT is licensed; place the RF2 Snapshot files in `data/`. The
heart-disease abstracts file is built the same way as in Stage 2.

## Run

```
python src/01_train_with_hierarchy_docs.py
python src/02_finetune_on_heart_abstracts.py
python src/03_score_heart_disease_pairs.py    # enter two concept IDs
```

Environment variables: `SNOMED_DIR`, `D2V_BASE_MODEL`, `D2V_MODEL`,
`HEART_ABSTRACTS` (defaults are in each script).

## Notes

This was an exploratory course project; the results are encouraging but would
need validation in a professional setting.
