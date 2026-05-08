from supabase import create_client

from app.core.config import settings


supabase = create_client(
    settings.SUPABASE_URL,
    settings.SUPABASE_KEY
)
if __name__ == "__main__":

    try:

        response = supabase.table("items").select("*").execute()

        print("✅ Supabase connected successfully!")

        print(response.data)

    except Exception as e:

        print("❌ Error connecting to Supabase:", e)