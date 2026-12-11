from bottle import run, route, request
from supabase import create_client, Client
import ollama
from sentence_transformers import SentenceTransformer

url = 'https://URL.supabase.co'
key = 'API KEY'

supabase: Client = create_client(url, key)

def ai(query):    
    response = ollama.chat(
        model="gpt-oss:120b", # Use a model that work on your system
        messages=[{"role": "user", 
                   "content": query}],
        )
    response = (response["message"]["content"])
    return response

def embed_create(text):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model.encode(text, normalize_embeddings=True).tolist()

def db_upsert(text, embed, response):
    supabase.table("ai_cache_semantic").upsert(
        {"request": text, "embedding": embed, "response": response},
        on_conflict="request").execute()

def db_search(embed, k=1):
    res = supabase.rpc(
        "match_semantic_cache",
        {"query_embed": embed, "match_count": k},
    ).execute()
    return res.data if res.data else None

@route('/', method=['GET', 'POST'])
def index():
    query=''
    response=''
    output=''
    if request.method == 'POST':
        query = request.forms['query']
        embed = embed_create(query)
        res_db = db_search(embed)
        if res_db is None or res_db[0]['similarity'] <= .5:
            response = ai(query)
            output = res_db
            db_upsert(query,embed,response)
        else:
            response = res_db[0]['response']
            output = f'Request: {res_db[0]['request']} -- Similarity: {res_db[0]['similarity']}'

    page = f'''
        <h1>AI App</h1>
        <form action="/" method="post">
        <input type="text" name="query">
        <input type="submit" value="Send">
        </form>
        <p><strong>{query}</strong></p>
        <p>{output}</p>
        <p>{response}<p>
        '''
    return page

run(host='0.0.0.0', port='8080')
