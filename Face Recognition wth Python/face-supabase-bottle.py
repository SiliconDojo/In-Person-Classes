from bottle import run, route, static_file, request, redirect, template
import face_recognition
from supabase import create_client

key ='API KEY'
url ='https://URL.supabase.co'
supabase = create_client(url,key)

UPLOAD_DIR='./pic/pic_compare' #Folder in pic folder

def find(image):
    encodings = face_recognition.face_encodings(face_recognition.load_image_file(image))
    rows = supabase.rpc("match_face", {"query": encodings[0].tolist()}).execute().data
    best = rows[0]
    return best

@route('/', method=['GET', 'POST'])
def index():
    upload = request.files.get('upload')
    if upload is None:  # GET, or submitted with no file chosen
        return template('face-page', pic2='NONE', pic1='NONE', info='NONE')
    try:
        upload.save(UPLOAD_DIR, overwrite = True)  # saves compared image as compare.png
        response_db = find(f'./{UPLOAD_DIR}/{upload.filename}')
    except:
        redirect('/')

    return template('face-page', pic2=response_db['name'], pic1=upload.filename, info=response_db)
    
@route('/pic/<filepath:path>')
def server_static(filepath):
    return static_file(filepath, root='./pic')

run(host='0.0.0.0', port='8080')
