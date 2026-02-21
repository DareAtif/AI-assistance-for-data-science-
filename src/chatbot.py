from src.vector_store import load_knowledge,create_embeddings,find_best_match

knowledge = load_knowledge("data/ai_knowledge.txt")

embedding = create_embeddings("data/ai_knowledge.txt")

def get_response(user_input):
    response = find_best_match(user_input,knowledge,embedding)

    return response.strip()