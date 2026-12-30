import face_recognition
from supabase import create_client
import os

key ='API KEY'
url ='https://URL.supabase.co'
supabase = create_client(url,key)

def process(path):
    path=f'./pic/{path}'
    image = face_recognition.load_image_file(path)
    encodings = face_recognition.face_encodings(image)
    return encodings[0] if encodings else None

def upsert(name, embedding):
    supabase.table("faces").upsert(
        {"name": name, "embedding": embedding.tolist()},
        on_conflict="name",
    ).execute()

faces = os.listdir('./pic')
for name in faces:
    try:
        embedding = process(name)
        if embedding is None:
            print(f'{name}: no face found, skipped')
            continue
        upsert(name, embedding)
        print(f'{name}: saved')
    except:
        print(f'{name}: fail')
        pass
