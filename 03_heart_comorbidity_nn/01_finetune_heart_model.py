import os

import gensim
from gensim.models.doc2vec import Doc2Vec, TaggedDocument

# Stage 2 model (input) and the heart-disease model produced here (output).
BASE_MODEL_PATH = os.environ.get("D2V_BASE_MODEL", "models/doc2vec_snomed.model")
MODEL_PATH = os.environ.get("D2V_MODEL", "models/doc2vec_heart.model")
# Filtered SNOMED descriptions of the true parent-child heart diseases, one per line.
FILTERED_DESCRIPTIONS = os.environ.get("FILTERED_DESCRIPTIONS", "data/SNOMED_Description.txt")
# Heart-disease PubMed abstracts, one abstract per line.
HEART_ABSTRACTS = os.environ.get("HEART_ABSTRACTS", "data/heart_disease_abstracts.txt")


def load_documents(path, tag_prefix):
    """One document per line, split into words, each with its own unique tag."""
    docs = []
    with open(path, "r", encoding="utf8") as f:
        for i, line in enumerate(f):
            words = gensim.utils.simple_preprocess(line)
            if words:
                docs.append(TaggedDocument(words, [f"{tag_prefix}{i}"]))
    return docs


def train_on(model, docs):
    model.build_vocab(docs, update=True)
    model.train(docs, total_examples=len(docs), epochs=model.epochs)


print("start")
model = Doc2Vec.load(BASE_MODEL_PATH)

# ---------------------------------------------------------------------------
# STEP 1: hierarchy-tagged training  (PSEUDO-CODE)
#
# Representative outline of the original hierarchy-tagged training step. The
# original script is not included in this repository.
#
#   FOR each active concept in the SNOMED CT Description file:
#       name     = the concept's fully specified name
#       parents  = names of concepts reached by "is a" relationships where this
#                  concept is the SOURCE
#       children = names of concepts reached by "is a" relationships where this
#                  concept is the DESTINATION
#       tag      = one unique tag for this concept
#
#       docs += TaggedDocument(words(name),     [tag])
#       docs += TaggedDocument(words(parents),  [tag])
#       docs += TaggedDocument(words(children), [tag])
#   END FOR
#
#   model.build_vocab(docs, update=True)
#   model.train(docs, total_examples=len(docs), epochs=model.epochs)
#
# Because the three documents share one tag, the concept's vector learns the
# disease together with the diseases above and below it in the hierarchy.
# ---------------------------------------------------------------------------

# STEP 2: filtered SNOMED descriptions of the true parent-child heart diseases
train_on(model, load_documents(FILTERED_DESCRIPTIONS, "snomed_"))
print("descriptions done")

# STEP 3: heart-disease PubMed abstracts (trained after step 2, then saved)
train_on(model, load_documents(HEART_ABSTRACTS, "abstract_"))
print("abstracts done")

os.makedirs(os.path.dirname(MODEL_PATH) or ".", exist_ok=True)
model.save(MODEL_PATH)
print("finish")
