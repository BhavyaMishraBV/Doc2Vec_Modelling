import os

# Doc2Vec model produced by 02_train_doc2vec.py (retrained and saved in place).
MODEL_PATH = os.environ.get("D2V_MODEL", "models/doc2vec_snomed.model")
# Text file of PubMed abstracts, one abstract per line.
ABSTRACTS_FILE = os.environ.get("ABSTRACTS_FILE", "data/pubmed_abstracts.txt")

from gensim.models.doc2vec import Doc2Vec, TaggedDocument
from nltk.tokenize import word_tokenize
import numpy as np
import gensim



disc=open(ABSTRACTS_FILE,'r',encoding="utf8")
print("start")
line=disc.readline()
#print (a)
doc=[]
i=0
while line:
    try:
        lines = gensim.utils.simple_preprocess(line)  # split into word tokens
        tag = [f"abstract_{i}"]  # unique string tag, so it cannot clash with the first model's tags
        #print (i," ####",line)
        doc.append(gensim.models.doc2vec.TaggedDocument(lines, tag))
        i+=1
        line=disc.readline()
    except TypeError:
        print("error",i)

#vocabulary = gensim.corpora.Dictionary(doc)
model = Doc2Vec.load(MODEL_PATH)
model.build_vocab(doc, update=True)
model.train(doc, total_examples=model.corpus_count, epochs=model.epochs)

   
disc.close()


model.save(MODEL_PATH)
print("finish")
