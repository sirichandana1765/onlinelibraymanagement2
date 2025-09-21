import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Load env variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)
def update_member_email(member_id: int, new_email: str):
    resp = sb.table("members").update({"email": new_email}).eq("member_id", member_id).execute()
    return resp.data


if __name__ == "__main__":
    member_id = int(input("Enter member ID: ").strip())
    new_email = input("Enter new email: ").strip()
    updated = update_member_email(member_id, new_email)
    print("✅ Updated member:", updated)
