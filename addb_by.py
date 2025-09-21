# add_product.py
import os
from supabase import create_client, Client  # pip install supabase
from dotenv import load_dotenv  # pip install python-dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)
 
def search_books(term: str):
    resp = (
        sb.table("books")
        .select("*")
        .or_(f"title.ilike.%{term}%,author.ilike.%{term}%,category.ilike.%{term}%")
        .execute()
    )
    return resp.data

if __name__ == "__main__":
    term = input(" Enter search term: ").strip()
    results = search_books(term)
    if results:
        print(" Search Results:")
        for b in results:
            print(f"{b['book_id']} | {b['title']} by {b['author']} | Stock: {b['stock']}")
    else:
        print("No matching books.")

 
