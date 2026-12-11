import os
from supabase import create_client, Client

url = 'https://URL.supabase.co'
key = 'API KEY'

supabase: Client = create_client(url, key)

# Insert
supabase.table("todos").insert({"task": "write docs", "done": False}).execute()

# Select
res = supabase.table("todos").select("*").eq("done", False).execute()
print(res.data)

# Update
supabase.table("todos").update({"done": True}).eq("id", 1).execute()

# Delete
supabase.table("todos").delete().eq("id", 1).execute()
