from bottle import run, route, static_file, request, abort, redirect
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
    print(k, len(res.data))
    return res.data

@route('/upload', method='POST')
def do_upload():
    upload = request.files.get('upload')
    try:
        upload.save(UPLOAD_DIR)  # won't overwrite by default
        res_embed = embed_create(f'./pic/{upload.filename}')
        print(res_embed)
        db_upsert(upload.filename, res_embed)
        res_search = db_search(res_embed, k=20)
    except IOError:
        redirect('/')

    gallery = '<div style="display: flex;flex-wrap: wrap; justify-content: flex-start;">'
    for x in res_search:
        picture = f'''
                    <div style="border:2px solid black;">
                    {x['name']}
                    <br>
                    {x['similarity']}
                    <br>
                    <img style="height:300px;width:auto" src="./pic/{x['name']}">
                    </div>'''
        gallery+=picture
    gallery+="</div>"

    page = f"""
            <img style='height:300px;width:auto;' src='./pic/{upload.filename}'>
            <br>
            {gallery}
            """
    return f'Saved {upload.filename}<br>{page}'

@route('/')
def index():
    form = '''
        <form action="/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="upload">
        <input type="submit" value="Upload">
        </form>
        '''
    return(form)

@route('/pic/<filepath:path>')
def server_static(filepath):
    return static_file(filepath, root='./pic')

run(host='0.0.0.0', port='8080')
