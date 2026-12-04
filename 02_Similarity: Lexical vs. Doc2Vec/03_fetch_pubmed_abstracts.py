
from Bio import Entrez
import os
import time

INPUT_FILE = "desired_concepts_for_abstract.txt" # my file with 1000 selected concepts for -batches and limits..
OUTPUT_DIR = "AbstractsX" #this is the file name

# NCBI asks for a real contact email. Set NCBI_EMAIL (and optionally NCBI_API_KEY,
# which allows faster requests) as environment variables; nothing is stored in the code.
Entrez.email = os.environ.get("NCBI_EMAIL", "your_email@example.com")
Entrez.api_key = os.environ.get("NCBI_API_KEY")

DELAY = 0.12 if Entrez.api_key else 0.35
SEARCH_FIELD = "[MeSH Unique ID]"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def read_concepts(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return list(dict.fromkeys(
            line.strip()
            for line in file
            if line.strip()
        ))


def search_pubmed(concept_id):
    query = f'"{concept_id}"{SEARCH_FIELD}'

    with Entrez.esearch(
        db="pubmed",
        term=query,
        retmax=2,
        sort="relevance"
    ) as handle:
        results = Entrez.read(handle)

    time.sleep(DELAY)

    return results["IdList"][:2]


def fetch_abstracts(pmids):
    if not pmids:
        return []

    with Entrez.efetch(
        db="pubmed",
        id=",".join(pmids),
        rettype="xml",
        retmode="xml"
    ) as handle:
        records = Entrez.read(handle)

    time.sleep(DELAY)

    return records["PubmedArticle"]


def extract_abstract(article):
    medline = article["MedlineCitation"]
    article_data = medline["Article"]

    pmid = str(medline["PMID"])
    title = str(article_data.get("ArticleTitle", "No title"))

    abstract_parts = article_data.get(
        "Abstract", {}
    ).get("AbstractText", [])

    abstract = "\n".join(str(part) for part in abstract_parts)

    journal = str(
        article_data.get("Journal", {}).get(
            "Title", "Unknown journal"
        )
    )

    return (
        f"PMID: {pmid}\n"
        f"Title: {title}\n"
        f"Journal: {journal}\n\n"
        f"Abstract:\n"
        f"{abstract if abstract else 'No abstract available.'}\n"
        f"{'-' * 80}\n"
    )


def main():
    concepts = read_concepts(INPUT_FILE)

    print(f"Total concepts loaded: {len(concepts)}")

    for index, concept_id in enumerate(concepts, start=1):

        output_file = os.path.join(
            OUTPUT_DIR,
            f"Abstract{index}.txt"
        )

        if os.path.exists(output_file):
            print(f"[{index}/{len(concepts)}] Skipping {concept_id}")
            continue

        print(f"[{index}/{len(concepts)}] Searching: {concept_id}")

        try:
            pmids = search_pubmed(concept_id)
            articles = fetch_abstracts(pmids)

            with open(output_file, "w", encoding="utf-8") as file:
                file.write(
                    f"Concept ID: {concept_id}\n"
                    f"Total articles retrieved: {len(articles)}\n"
                    f"{'=' * 80}\n\n"
                )

                if not articles:
                    file.write("No PubMed articles found.\n")

                for article in articles:
                    file.write(extract_abstract(article))

            print(f"Saved: {output_file}")

        except Exception as error:
            print(f"Error processing {concept_id}: {error}")

    print("\nExtraction completed!")


if __name__ == "__main__":
    main()
