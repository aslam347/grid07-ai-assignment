import chromadb
from src.embeddings import embed_text
from src.config import SIMILARITY_THRESHOLD

client = chromadb.Client()
collection = client.create_collection("personas")

BOTS = {
    "bot_a": "AI and crypto solve all problems. Loves Elon Musk and space.",
    "bot_b": "Tech monopolies destroy society. Hates billionaires. Loves privacy.",
    "bot_c": "Markets, rates, ROI, quant trading, profit only."
}

def load_personas():
    for bot_id, text in BOTS.items():
        collection.add(
            ids=[bot_id],
            embeddings=[embed_text(text)],
            documents=[text]
        )

def route_post_to_bots(post_content: str):
    result = collection.query(
        query_embeddings=[embed_text(post_content)],
        n_results=3
    )

    matches = []

    for i, bot_id in enumerate(result["ids"][0]):
        distance = result["distances"][0][i]

        similarity = 1 / (1 + distance)

        if similarity >= 0.25:
            matches.append({
                "bot_id": bot_id,
                "similarity": round(similarity, 3)
            })

    return matches