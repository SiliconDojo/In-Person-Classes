from bottle import run, route, static_file, request, abort, redirect
import os
from supabase import create_client, Client
import ollama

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

def db_select(query):
    response = (
        supabase.table("ai_cache")
        .select("*")
        .eq("query", query)
        .limit(1)
        .execute()
    )
    return response.data[0]["response"] if response.data else None

def db_insert(query, response):
    response = (
        supabase.table("ai_cache")
        .insert({"query": query, "response": response})
        .execute()
    )

def db_upsert(query, response):
    return (
        supabase.table("ai_cache")
        .upsert({"query": query, "response": response})
        .execute()
    )

@route('/', method=['GET', 'POST'])
def index():
    query=''
    response=''
    if request.method == 'POST':
        query = request.forms['query']
        res_db = db_select(query)
        if res_db is None:
            response = ai(query)
            db_upsert(query,response)
        else:
            response = res_db
  
    page = f'''
        <h1>AI App</h1>
        <form action="/" method="post">
        <input type="text" name="query">
        <input type="submit" value="Send">
        </form>
        <p><strong>{query}</strong></p>
        <p>{response}<p>
        '''
    return page

run(host='0.0.0.0', port='8080')
