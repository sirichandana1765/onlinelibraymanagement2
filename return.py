import os
from datetime import datetime
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)


def return_book(member_id: int, book_id: int):
    # Step 1: Find active borrow record
    record = sb.table("borrow_records").select("*") \
        .eq("member_id", member_id).eq("book_id", book_id).is_("return_date", None).execute()

    if not record.data:
        print("❌ No active borrow record found for this member & book.")
        return None

    record_id = record.data[0]["record_id"]

    # Step 2: Update return_date
    sb.table("borrow_records").update({
        "return_date": datetime.utcnow().isoformat()
    }).eq("record_id", record_id).execute()

    # Step 3: Increase stock back
    book = sb.table("books").select("stock").eq("book_id", book_id).execute()
    if not book.data:
        print("⚠️ Book not found while updating stock.")
        return None

    stock = book.data[0]["stock"]
    sb.table("books").update({"stock": stock + 1}).eq("book_id", book_id).execute()

    print("✅ Book returned successfully!")
    return record_id


if __name__ == "__main__":
    member_id = int(input("Enter member ID: ").strip())
    book_id = int(input("Enter book ID: ").strip())
    return_book(member_id, book_id)
