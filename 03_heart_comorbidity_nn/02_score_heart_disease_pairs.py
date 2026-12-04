import os

# Folder holding the SNOMED CT RF2 Snapshot files. Set SNOMED_DIR to change it.
DATA_DIR = os.environ.get("SNOMED_DIR", "data")
# Stage 2 model (input) and the heart-disease model produced in this stage (output).
# Set D2V_BASE_MODEL / D2V_MODEL to change them.
BASE_MODEL_PATH = os.environ.get("D2V_BASE_MODEL", "models/doc2vec_snomed.model")
MODEL_PATH = os.environ.get("D2V_MODEL", "models/doc2vec_heart.model")
# Text file of heart-disease PubMed abstracts, one per line. Set HEART_ABSTRACTS to change it.
HEART_ABSTRACTS = os.environ.get("HEART_ABSTRACTS", "data/heart_disease_abstracts.txt")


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
    print("spatial cosine similarity", similarity*100)
    
    score = cosine_similarity([vector1], [vector2])[0][0]
    similarity_score = (score + 1) / 2   
    print("Similarity score:", similarity_score*100)
    
    pearson=pearson_correlation(vector1, vector2)
    print("pearson_corr= ",pearson*100)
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
## we measure this against the parent child relation identified for 100 heart diseases into a custom dataset using the relationship identifier established in earlier works.
## we run the above code for all those concepts and store their similarity scores for both score metrics.    
##I am ommiting the exact comparision and validation here, But here is the psuedo code,

##BEGIN PIPELINE
##
##    INITIALIZE
##
##        Load ground-truth parent-child relationships
##        Load Pearson similarity results
##        Load Cosine similarity results
##
##    STEP 1: PREPROCESSING
##
##        Read ground-truth relationship file
##
##        Extract:
##            Parent disease
##            Child disease
##
##        Normalize disease names
##        Remove duplicate relationships
##
##        Store ground-truth relationships in a set
##
##
##    STEP 2: LOAD PREDICTED RELATIONSHIPS
##
##        Read Pearson similarity file
##        Read Cosine similarity file
##
##        For each file:
##            Extract disease pair
##            Extract similarity score
##            Normalize disease names
##
##        Store predicted pairs separately
##
##
##    STEP 2B: NORMALIZE SCORES TO A COMMON 0-1 SCALE
##
##        The raw scores printed above live on different ranges (the halved
##        spatial cosine runs from -0.5 to 0.5), so before comparing measures
##        each one is normalized across all scored pairs:
##
##            Find the lowest and highest predicted score for the measure
##            Model the scores as a normal distribution centered on the
##                median, spanning that lowest-to-highest range
##            Replace each score with its normal CDF value (0 to 1)
##
##        The 66% / 75% cutoffs below apply to these normalized scores.
##
##
##    STEP 3: THRESHOLD CLASSIFICATION
##
##        FOR each predicted disease pair:
##
##            IF similarity score < 66%:
##                DISCARD pair
##
##            ELSE IF similarity score >= 66%
##                    AND similarity score <= 75%:
##                CLASSIFY as SIMILAR
##
##            ELSE IF similarity score > 75%:
##                CLASSIFY as STRONG SIMILARITY
##
##        END FOR
##
##
##    STEP 4: GROUND-TRUTH VALIDATION
##
##        FOR each predicted pair:
##
##            Compare predicted disease pair
##            Against ground-truth parent-child relationships
##
##            IF predicted pair exists in ground truth:
##                CLASSIFY as TRUE POSITIVE
##
##            ELSE:
##                CLASSIFY as FALSE POSITIVE
##
##        END FOR
##
##
##    STEP 5: PERFORMANCE CALCULATION
##
##        Calculate:
##
##            TRUE POSITIVES = Number of correctly predicted
##                             parent-child relationships
##
##            FALSE POSITIVES = Number of predicted relationships
##                              absent from ground truth
##
##            PRECISION = TRUE POSITIVES /
##                        (TRUE POSITIVES + FALSE POSITIVES)
##
##            PRECISION_PERCENTAGE = PRECISION * 100
##
##
##    STEP 6: DISPLAY RESULTS
##
##        Display Pearson results:
##            Total predicted pairs
##            True positive matches
##            False positive matches
##            Precision percentage
##
##        Display Cosine results:
##            Total predicted pairs
##            True positive matches
##            False positive matches
##            Precision percentage
##
##        Display similarity bucket results:
##            Similar (66%-75%)
##            Strong Similarity (>75%)
##
##        Display overall comparison
##
##END PIPELINE
