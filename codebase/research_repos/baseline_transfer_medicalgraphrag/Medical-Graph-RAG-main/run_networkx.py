import os
from utils_networkx import TripleGraph

def load_dataset_files(data_path):
    files = [f for f in os.listdir(data_path) if os.path.isfile(os.path.join(data_path, f))]
    contents = []
    for file in files:
        with open(os.path.join(data_path, file), 'r', encoding='utf-8') as f:
            contents.append(f.read())
    return contents

import spacy

nlp = spacy.load("en_core_web_sm")

def extract_triples_from_text(text):
    # Use spaCy NER to extract entities and create triples
    doc = nlp(text)
    entities = [ent.text for ent in doc.ents]
    triples = []
    for i in range(len(entities) - 1):
        subj = entities[i]
        pred = "related_to"
        obj = entities[i + 1]
        triples.append((subj, pred, obj))
    return triples

def main():
    data_path = "./Medical-Graph-RAG-main/dataset_esg_dummy"
    tg = TripleGraph()
    dataset_texts = load_dataset_files(data_path)
    for text in dataset_texts:
        triples = extract_triples_from_text(text)
        for subj, pred, obj in triples:
            tg.add_triple(subj, pred, obj)
    print("Stored triples:")
    for triple in tg.get_triples():
        print(triple)
    tg.visualize()

if __name__ == "__main__":
    main()
