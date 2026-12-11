import os
from sentence_transformers import SentenceTransformer
from supabase import create_client, Client
from PIL import Image

UPLOAD_DIR = './pic'

url = 'https://URL.supabase.co'
key = 'API KEY'

supabase: Client = create_client(url, key)
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_create(image):
    model = SentenceTransformer('clip-ViT-B-32')
    image = f'./{UPLOAD_DIR}/{image}'
    img = Image.open(image)
    embedding = model.encode(img)
    return embedding

def db_upsert(image, embed):
    return (
        supabase.table("vector_image")
        .upsert({"name": image, "embedding": embed.tolist()}, on_conflict="name")
        .execute()
    )

def db_search(embed, k=10):
    res = supabase.rpc(
        "match_images",
        {"query_embed": embed.tolist(), "match_count": k},
    ).execute()
    return res.data

while True:
    image = input('Picture Name')
    embed_image = embed_create(image)
    db_results = db_search(embed_image)
    for x in db_results:
        print(x)
