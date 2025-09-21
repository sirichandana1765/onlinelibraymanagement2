import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)


def update_book_stock(book_id: int, added_stock: int):
    # Get current stock
    current = sb.table("books").select("stock").eq("book_id", book_id).execute()
    if not current.data:
        print(" Book not found.")
        return

    new_stock = current.data[0]["stock"] + added_stock
    resp = sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute()
    return resp.data


if __name__ == "__main__":
    book_id = int(input("Enter book ID: ").strip())
    added_stock = int(input("Enter number of new copies: ").strip())
    updated = update_book_stock(book_id, added_stock)
    print(" Updated stock:", updated)

