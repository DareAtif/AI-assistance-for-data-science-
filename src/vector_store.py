from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def load_knowledge(file_path):
    with open(file_path,"r",encoding="utf-8") as f:
        texts = f.read().splitlines()
        return texts

def create_embeddings(texts):
    embeddings = model.encode(texts)
    return np.array(embeddings) 



def find_best_match(query,texts,embeddings):
    # convert query to embedding and reshape
    query_embedding = model.encode([query])

    query_embedding = np.array(query_embedding.reshape(1,-1))
    # calculate similarity
    similarities = cosine_similarity(query_embedding,embeddings)
    # get best index
    index = np.argmax(similarities)

    return texts[index]      