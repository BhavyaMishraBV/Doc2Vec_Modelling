## Doc2Vec Modelling: From SNOMED CT Navigation to Disease Similarity

Three projects built over three semesters at Manhattan University, each one
starting from a question the previous one raised.

| Stage | Course and term | Language | What it does |
|---|---|---|---|
| [01 SNOMED navigator](01_snomed_navigator_java/) | Object-Oriented Programming with Java (Honors), Fall 2022 | Java | Command-line explorer for the SNOMED CT medical terminology: parents, children, and lateral relationships of a concept |
| [02 Lexical vs. Doc2Vec](02_similarity_lexical_vs_doc2vec/) | Python Programming (Honors), Spring 2023 | Python | Two ways of finding similar medical terms: a word-based rule and a trained Doc2Vec model |
| [03 Heart comorbidity](03_heart_comorbidity_nn/) | Neural Networks and Learning Systems, Fall 2023 | Python | Doc2Vec fine-tuned on heart disease to score how closely two diseases are related, 0–100 |

## The story

Stage 1 was about navigating the terminology by hand. Stage 2 asked whether
similar terms could be found automatically, first from the words alone and then
with a learned model. Stage 3 asked whether those similarity scores could say
something useful about how likely one heart disease is to accompany another.

## Data and licensing

SNOMED CT is licensed content, so no data, trained models, or downloaded
abstracts are in this repository. Download an RF2 *Snapshot* release (free for US
users through NLM/UMLS), put the `Concept`, `Description` and `Relationship`
files in `data/`, and the scripts will build everything else.

## Running

From the repository root. Python scripts need `gensim` (4.x), `nltk`,
`scikit-learn`, `scipy`, `numpy`, and `biopython` (PubMed fetch only). Java
needs a JDK.

```
# Stage 1
javac -d out 01_snomed_navigator_java/src/honors_360/*.java
java -cp out honors_360.Honors_360 data

# Stage 2 and 3: see each folder's README for the run order
```

## Acknowledgements

With thanks to Dr. Ankur Agarwal (stages 1 and 2) and Dr. Igor Aizenberg
(stage 3) for their mentoring.

## License

See [LICENSE](LICENSE). The license covers this code only, not SNOMED CT,
PubMed, or any other third-party data.
