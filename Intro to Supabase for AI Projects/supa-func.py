from supabase import create_client, Client
import json

url = 'https://URL.supabase.co'
key = 'API KEY'

supabase: Client = create_client(url, key)

response = supabase.functions.invoke(
    "hello-world",
    invoke_options={"body": {"name": "Functions"}}
)

response = json.loads(response)
print(response)
print(response['message'])
