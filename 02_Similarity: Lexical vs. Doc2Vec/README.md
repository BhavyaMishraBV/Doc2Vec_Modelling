# 02 — Similarity: Lexical vs. Doc2Vec (Python)

*Honors project, for Python COurse, Sprig 2023. Stage 2 of 3 in the
[Doc2Vec Modelling](../README.md).*

Stage 1 let me navigate SNOMED CT by hand. This stage asks a new question:
**can I find similar medical terms automatically?** I built two ways to do it and
compared them:

1. **Lexical method** — rule-based, looks only at the words in a term's name.
2. **Doc2Vec method** — a model trained on medical terminology that scores how
   close two concepts are in meaning.

## What's in `src/`

| File | What it does |
|---|---|
| `01_lexical_similarity.py` | Given a concept ID, finds similar terms by word comparison and prints each match's parent and child counts |
| `02_train_doc2vec.py` | Trains a Doc2Vec model (50-dimension vectors, 100 epochs) on the SNOMED CT description terms |
| `03_fetch_pubmed_abstracts.py` | Downloads PubMed abstracts for a list of MeSH IDs (top 2 per concept, via NCBI Entrez) |
| `04_retrain_on_abstracts.py` | Optional: continues training the saved model on the abstracts |
| `05_doc2vec_similarity.py` | Takes two concept IDs, looks up their names, and prints a similarity score |

## How it works

**Lexical method (`01`).** For a chosen concept, a candidate term counts as
similar when it has the same number of words, carries the same semantic tag
(for example, the trailing "(disorder)"), and differs from the original in
exactly one word. For each match the script also prints how many parents and
children the candidate has, using the same is-a relationships as Stage 1.

**Doc2Vec method (`02`, `04`, `05`).**
1. Each description term from the SNOMED CT Description file becomes one
   training document.
2. A Doc2Vec model learns a 50-dimension vector space from them.
3. Optionally, the model is trained further on PubMed abstracts. I fetched the
   abstracts with `03` (1,000 selected concepts, up to 2 abstracts each) and
   concatenated them by hand into a single text file, one abstract per line.
4. To compare two concepts, `05` looks up each concept's name, infers a vector
   for each, and prints the cosine similarity. It prints two versions of the
   score: cosine similarity divided by 2, and (cosine + 1) / 2, which maps the
   result onto a 0–1 scale.

## Data and model (not included)

- **SNOMED CT** is licensed, so no data files are in this repo. Download an RF2
  *Snapshot* release (free for US users through NLM/UMLS) and place
  `Concept.txt`, `Description.txt` and `Relationship.txt` in a `data/` folder.
- **PubMed abstracts** are not included either. `03` rebuilds them from a list of
  MeSH Unique IDs, one per line.
- **The trained model is not included**, because it is built from licensed
  SNOMED CT text. `02` recreates it.

## Setup and run

Requires Python 3 and: `gensim` (4.x), `nltk`, `scikit-learn`, `scipy`,
`numpy`, `biopython`.

Paths are configured through environment variables (all optional):

| Variable | Default | Meaning |
|---|---|---|
| `SNOMED_DIR` | `data` | folder with the SNOMED files |
| `D2V_MODEL` | `models/doc2vec_snomed.model` | where the model is saved and loaded |
| `ABSTRACTS_FILE` | `data/pubmed_abstracts.txt` | abstracts file used by `04` |
| `NCBI_EMAIL`, `NCBI_API_KEY` | none | contact email and optional key for PubMed |

```
python src/02_train_doc2vec.py         # build the model
python src/05_doc2vec_similarity.py    # enter two concept IDs
python src/01_lexical_similarity.py    # enter one concept ID
```

For the optional PubMed step: run `03`, combine the output files into one
text file, then run `04`.

## Notes

- Doc2Vec infers vectors with a random element, so the same pair can score
  slightly differently from run to run.
- Document tags are row numbers, not SNOMED concept IDs.

## What this led to

With a way to score how close two terms are, the next question was whether those
scores could say something useful about disease risk. That is
[Stage 3](../03_heart_comorbidity_nn/).
