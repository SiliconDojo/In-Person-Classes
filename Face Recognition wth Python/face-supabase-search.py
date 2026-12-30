import face_recognition
from supabase import create_client

key ='API KEY'
url ='https://URL.supabase.co'
supabase = create_client(url,key)

image = "./pic/obama.png"

encodings = face_recognition.face_encodings(face_recognition.load_image_file(image))
if not encodings:
    raise SystemExit(f"No face found in {image}")

rows = supabase.rpc("match_face", {"query": encodings[0].tolist()}).execute().data
if not rows:
    raise SystemExit("The faces table is empty")

for pic in rows:
    print(pic)
