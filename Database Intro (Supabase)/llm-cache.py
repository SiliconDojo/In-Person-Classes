import ollama
from supabase import create_client, Client

url = 'URL'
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
        supabase.table("chat")
        .select("*")
        .eq("query", query)
        .limit(1)
        .execute()
    )
    return response.data[0]["response"] if response.data else None

def db_insert(query, response):
    response = (
        supabase.table("chat")
        .insert({"query": query, "response": response})
        .execute()
    )
    
while True:
    query = input('Query: ')
    query = f'Answer in less than 100 words - {query}'
    response_db = db_select(query) # Check if there is a record
    if response_db is None: # If no record send query to AI and insert results into db
        response = ai(query)
        db_insert(query, response)
    else: # response equals value from database
        response = response_db

    print(query)
    print(response)
    print('******')
