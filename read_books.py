import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Load env variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def list_books():
    resp = sb.table("books").select("*").execute()
    return resp.data

if __name__ == "__main__":
    books = list_books()
    if books:
        print(" All Books:")
        for b in books:
            print(f"{b['book_id']} | {b['title']} by {b['author']} | Stock: {b['stock']}")
    else:
        print("No books found.")

