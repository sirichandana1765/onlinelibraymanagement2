import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)


def borrow_book(member_id: int, book_id: int):
    # Step 1: Check stock
    book = sb.table("books").select("stock").eq("book_id", book_id).execute()
    if not book.data:
        print(" Book not found.")
        return None

    stock = book.data[0]["stock"]
    if stock <= 0:
        print("Book not available (out of stock).")
        return None

    # Step 2: Decrease stock
    sb.table("books").update({"stock": stock - 1}).eq("book_id", book_id).execute()

    # Step 3: Insert borrow record
    record = sb.table("borrow_records").insert({
        "member_id": member_id,
        "book_id": book_id
    }).execute()

    print(" Book borrowed successfully!")
    return record.data


if __name__ == "__main__":
    member_id = int(input("Enter member ID: ").strip())
    book_id = int(input("Enter book ID: ").strip())
    borrow_book(member_id, book_id)
