import os
from sentence_transformers import SentenceTransformer
from supabase import create_client, Client
from PIL import Image

UPLOAD_DIR = './pic'

url = 'https://URL.supabase.co'
key = 'API KEY'

supabase: Client = create_client(url, key)

def embed_create(image):
    model = SentenceTransformer('clip-ViT-B-32')
    img = Image.open(image)
    embedding = model.encode(img)
    return embedding

def db_upsert(image, embed):
    return (
        supabase.table("vector_image")
        .upsert({"name": image, "embedding": embed.tolist()}, on_conflict="name")
        .execute()
    )

dir_list = os.listdir(UPLOAD_DIR)
for file in dir_list:
    try:
        res_embed = embed_create(f'./{UPLOAD_DIR}/{file}')
        print(res_embed)
        db_upsert(file, res_embed)
        print(file)
    except:
        pass
    

