from app.db.supabase import supabase


def create_item(item_data: dict) -> dict:
    response = supabase.table("items").insert(item_data).execute()
    return response.data[0]


def get_items() -> list:
    response = supabase.table("items").select("*").execute()
    return response.data


def update_item(item_id: str, item_data: dict):
    response = (
        supabase.table("items")
        .update(item_data)
        .eq("id", item_id)
        .execute()
    )

    if not response.data:
        return None

    return response.data[0]


def delete_item(item_id: str) -> bool:
    response = (
        supabase.table("items")
        .delete()
        .eq("id", item_id)
        .execute()
    )

    return len(response.data) > 0