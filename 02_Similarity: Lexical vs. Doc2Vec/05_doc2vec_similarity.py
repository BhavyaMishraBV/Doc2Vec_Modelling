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
from sklearn.metrics.pairwise import euclidean_distances

from scipy import spatial
import numpy as np
from sklearn.metrics.pairwise import sigmoid_kernel
import gensim

def pearson_correlation(x, y):
    mean_x = np.mean(x)
    mean_y = np.mean(y)
    numerator = np.sum((x - mean_x) * (y - mean_y))
    denominator = np.sqrt(np.sum((x - mean_x)**2)) * np.sqrt(np.sum((y - mean_y)**2))
    return numerator / denominator


def similarD2V(a,b):
    string1 = a
    string2 = b

    words1 = gensim.utils.simple_preprocess(b)
    words2 = gensim.utils.simple_preprocess(a)
    model = Doc2Vec.load(MODEL_PATH)
    vector1 = model.infer_vector(words1)
    vector2 = model.infer_vector(words2)
    similarity = (1 - spatial.distance.cosine(vector1, vector2))/2
    print("spatial cosine similarity", similarity)
    
    score = cosine_similarity([vector1], [vector2])[0][0]
    similarity_score = (score + 1) / 2   
    print("Similarity score:", similarity_score)
    
    pearson= pearson_correlation(vector1, vector2)
    #print("pearson_corr= ",pearson)
    #pub med

def getConceptName(id):
    concept=open(data_path('Description.txt'),'r',encoding="utf8")
    count=0
    l=concept.readline()
    l=concept.readline()
    while (l!=''):
        line=l.rstrip('\n')
        temp=line.split('\t')
        if ((temp[4]==id) and (temp[2]!='0')and(temp[6]=="900000000000003001")):
            count+=1;
            print(temp[7]);
            return temp[7]            
        l=concept.readline()
    if count==0:
        print("description not found")
        return("N/A")
    concept.close()

def main():
    print("enter two concept ids to find similarity")
    a=(input())
    b=(input())
    name1=getConceptName(a)
    name2=getConceptName(b)
    similarD2V(name1,name2)
main()

