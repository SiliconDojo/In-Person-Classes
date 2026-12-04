from supabase import create_client, Client
from sentence_transformers import SentenceTransformer

url = 'USERNAME'
key = 'PASSWORD'

supabase: Client = create_client(url, key)
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_create(text):
    embs = model.encode(text, normalize_embeddings=True).tolist()
    return(embs)

def db_upsert(text, embed):
    return (
        supabase.table("semantic")
        .upsert({"text": text, "embed": embed}, on_conflict="text")
        .execute()
    )

while True:
    query = input('Text for Embed:  ')
    embed = embed_create(query)
    db_upsert(query,embed)
    print(embed)
