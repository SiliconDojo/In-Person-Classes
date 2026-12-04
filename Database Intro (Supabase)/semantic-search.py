from sentence_transformers import SentenceTransformer
from supabase import create_client, Client

url = 'USERNAME'
key = 'PASSWORD'

supabase: Client = create_client(url, key)
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_create(text):
    return model.encode(text, normalize_embeddings=True).tolist()

def db_upsert(text, embed):
    return (
        supabase.table("semantic")
        .upsert({"text": text, "embed": embed}, on_conflict="text")
        .execute()
    )

def db_search(embed, k=5):
    res = supabase.rpc(
        "match_semantic",
        {"query_embed": embed, "match_count": k},
    ).execute()
    return res.data

while True:
    query = input("Text for Embed (blank to quit): ").strip()
    embed = embed_create(query)
    db_upsert(query, embed)
    print(f"Query: {query}")
    results = db_search(embed)
    for record in results:
        print(record)
