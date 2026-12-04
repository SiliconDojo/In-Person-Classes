from sentence_transformers import SentenceTransformer
from supabase import create_client, Client
from PIL import Image
import os

url = 'USERNAME'
key = 'PASSWORD'

supabase: Client = create_client(url, key)
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_create(image):
    model = SentenceTransformer('clip-ViT-B-32')
    image = f"./pic/{image}"
    img = Image.open(image)
    embedding = model.encode(img)

    return embedding

def db_upsert(image, embed):
    return (
        supabase.table("vector_image")
        .upsert({"name": image, "embedding": embed.tolist()}, on_conflict="name")
        .execute()
    )

def db_search(embed, k=5):
    res = supabase.rpc(
        "match_images",
        {"query_embed": embed.tolist(), "match_count": k},
    ).execute()
    return res.data

def embed_folder():
    folder = os.listdir('./pic')
    for file in folder:
        embed = embed_create(file)
        print(file)
        print(embed)
        db_upsert(file, embed)

# Uncomment to allow script to create embeds and add to database
# embed_folder()

while True:
    image = input("Image to Compare: ").strip()
    embed = embed_create(image)
    db_upsert(image, embed)
    print(f"Query: {image}")
    results = db_search(embed)
    for record in results:
        print(record)

    with open('gallery.htm', 'w') as file:
        file.write('<h1>Gallery</h1>')
        file.write(f'<img style="height:200px;width:auto;" src="./pic/{image}"><hr>')
        for record in results:
            file.write('<br>')
            file.write(f'{record['name']} -- {record['similarity']}<br>')
            file.write(f'<img style="height:200px;width:auto;" src="./pic/{record['name']}"><hr>')
