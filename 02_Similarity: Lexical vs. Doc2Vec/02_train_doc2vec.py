import os

# Folder holding the SNOMED CT RF2 Snapshot files (Description.txt). Set the
# SNOMED_DIR environment variable to change it.
DATA_DIR = os.environ.get("SNOMED_DIR", "data")
# Where the trained Doc2Vec model is saved / loaded. Set D2V_MODEL to change it.
MODEL_PATH = os.environ.get("D2V_MODEL", "models/doc2vec_snomed.model")


def data_path(name):
    return os.path.join(DATA_DIR, name)


from gensim.models.doc2vec import Doc2Vec, TaggedDocument
from nltk.tokenize import word_tokenize
from sklearn.metrics.pairwise import cosine_similarity
from scipy import spatial
import numpy as np
from sklearn.metrics.pairwise import sigmoid_kernel


disc=open(data_path('Description.txt'),'r',encoding="utf8")
line=disc.readline()
line=disc.readline()
print("start")
a=[]
i=0
while line!='':
    l=line.rstrip('\n').split('\t')
    temp=l[7]
    tagged_document = TaggedDocument(temp.split(), [str(i)])
    a.append(tagged_document)
    line=disc.readline()
    #print (i)
    i+=1
print("stage 1 completed")   
disc.close()
tagged=a
#print (a)
#p=a[0:len(a/3)]
model = Doc2Vec(tagged, vector_size=50, min_count=1, epochs=100)
os.makedirs(os.path.dirname(MODEL_PATH) or ".", exist_ok=True)
model.save(MODEL_PATH)
print("finish")

  
