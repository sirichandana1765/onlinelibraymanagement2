import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)


def top_borrowed_books(limit: int = 5):
    # Supabase doesn’t support GROUP BY directly in Python client,
    # so we use a raw SQL query.
    query = """
        SELECT b.title, b.author, COUNT(r.book_id) AS borrow_count
        FROM borrow_records r
        JOIN books b ON r.book_id = b.book_id
        GROUP BY b.book_id, b.title, b.author
        ORDER BY borrow_count DESC
        LIMIT %s;
    """ % limit

    resp = sb.rpc("exec_sql", {"query": query}).execute()
    return resp.data


if __name__ == "__main__":
    results = top_borrowed_books()
    print("📊 Top 5 Most Borrowed Books:")
    for row in results:
        print(f"- {row['title']} by {row['author']} → {row['borrow_count']} times")
