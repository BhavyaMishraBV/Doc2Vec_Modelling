import os

# Folder holding the SNOMED CT RF2 Snapshot files (Concept.txt, Description.txt,
# Relationship.txt). Set the SNOMED_DIR environment variable to change it.
DATA_DIR = os.environ.get("SNOMED_DIR", "data")


def data_path(name):
    return os.path.join(DATA_DIR, name)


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
    
def findActive(id):
    cHandler=open(data_path('Concept.txt'),'r',encoding="utf8")
    found=False
    l=cHandler.readline()
    l=cHandler.readline()
    line=l.rstrip('\n')
    while (line!=''):
        temp=line.split('\t')
        if (temp[0]==id):
            if temp[2]=='1':
                print ("it is active concept")
            else:
                print ("inactive concept")
            found=True
            break;
        l=cHandler.readline()
        line=l.rstrip('\n')
    cHandler.close()
    
def findSimilar(id):
    cpt=getConceptName(id)
    concept=cpt.split()
    disc=open(data_path('Description.txt'),'r',encoding="utf8")
    line=disc.readline()
    line=disc.readline()
    while line!='':
        l=line.rstrip('\n').split('\t')
        temp=l[7]
        act=l[2]
        listL=temp.split()
        deviation=0
        if len(listL)==len(concept) and act=='1' and isSameTag(listL,concept):
            for i,j in zip(concept[:-1],listL[:-1]):
                if i.upper()!=j.upper():
                    deviation+=1
            if deviation==1:
                print(temp,end=',')
                print("children:: ", countChild(l[4])," & parents:: ", countParents(l[4]))
        line=disc.readline()
    disc.close()

def isSameTag(a,b):
    if a[-1]==b[-1]:
        return True
    else:
        return False
def countParents(id):
    with open(data_path('Relationship.txt'), "r",encoding="utf8") as relation:
        lines = relation.readlines()
        count = 0
        for line in lines:
            temp = line.strip('\n').split("\t")
            if temp[4] == id and temp[2] != "0":
                if temp[7] == "116680003":
                    count += 1
        return count
def countChild(id):
    with open(data_path('Relationship.txt'), "r",encoding="utf8") as relation:
        lines = relation.readlines()
        count = 0
        for line in lines:
            temp = line.strip('\n').split("\t")
            if temp[5] == id and temp[2] != "0":
                if temp[7] =="116680003":
                    count += 1
        return count
def main():
    id=input("enter the concept id")
    #findActive(id)
    #c=getConceptName(id)
    findSimilar(id)
    
main()
    
