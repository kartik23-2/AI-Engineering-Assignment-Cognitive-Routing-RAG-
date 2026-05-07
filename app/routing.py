from app.vector_store import PersonaVectorStore

vector_store = PersonaVectorStore()


def route_post_to_bots(post_content: str, threshold: float = 0.60):
    results = vector_store.query(post_content)

    matched_bots = []

    ids = results["ids"][0]
    distances = results["distances"][0]

    for bot_id, distance in zip(ids, distances):
        similarity = 1 - distance

        if similarity >= threshold:
            matched_bots.append({
                "bot_id": bot_id,
                "similarity": round(similarity, 3)
            })

    return matched_bots
