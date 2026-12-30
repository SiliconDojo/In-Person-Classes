import face_recognition
from supabase import create_client

key ='API KEY'
url ='https://URL.supabase.co'
supabase = create_client(url,key)

image_path = "./pres_faces.png" # 3_faces.png 5_faces.png
image = face_recognition.load_image_file(image_path)

# 1. Detect all face boxes first (HOG is fast on CPU; CNN is more accurate on GPU)
locations = face_recognition.face_locations(image, model="cnn")
encodings = face_recognition.face_encodings(image, known_face_locations=locations)

if not encodings:
    raise SystemExit(f"No face found in {image_path}")

with open('face.html', 'w') as file:
    file.write('<div style="position: relative; display: inline-block;">')
    file.write(f'<img src="{image_path}">')
    # 2. Match every detected face against Supabase
    for idx, (box, encoding) in enumerate(zip(locations, encodings)):
        top, right, bottom, left = box
        response = supabase.rpc(
            "match_face",
            {"query": encoding.tolist()},
        ).execute()

        rows = response.data or []
        print(f"Face #{idx + 1} at (top={top}, right={right}, bottom={bottom}, left={left}):")
        if not rows:
            print("  No match")
            continue
        if rows[0]['distance'] < .60:
            print(rows[0])
            width = right - left
            height = bottom - top
            file.write(f'<div style="position: absolute; top: {top}px; left:{left}px; width: {width}px; height: {height}px; border: 3px solid red;">{rows[0]['name']}</div>')
        print('***')

    file.write('</div>')
