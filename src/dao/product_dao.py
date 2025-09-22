from typing import Optional, List, Dict
from src.config import SupabaseConfig

class ProductDAO:
    """Data-Access object for products table."""

    def __init__(self):
        self.sb = SupabaseConfig.get_client()

    def create(self, name: str, sku: str, price: float,
               stock: int = 0, category: str | None = None) -> Optional[Dict]:
        payload = {"name": name, "sku": sku, "price": price, "stock": stock}
        if category:
            payload["category"] = category

        # Insert product
        self.sb.table("products").insert(payload).execute()

        # Fetch the inserted product by SKU
        resp = (
            self.sb.table("products")
            .select("*")
            .eq("sku", sku)
            .limit(1)
            .execute()
        )
        return resp.data[0] if resp.data else None

    def get_by_id(self, prod_id: int) -> Optional[Dict]:
        resp = (
            self.sb.table("products")
            .select("*")
            .eq("prod_id", prod_id)
            .limit(1)
            .execute()
        )
        return resp.data[0] if resp.data else None

    def get_by_sku(self, sku: str) -> Optional[Dict]:
        resp = (
            self.sb.table("products")
            .select("*")
            .eq("sku", sku)
            .limit(1)
            .execute()
        )
        return resp.data[0] if resp.data else None

    def update(self, prod_id: int, fields: Dict) -> Optional[Dict]:
        # Update product
        self.sb.table("products").update(fields).eq("prod_id", prod_id).execute()

        # Return updated product
        resp = (
            self.sb.table("products")
            .select("*")
            .eq("prod_id", prod_id)
            .limit(1)
            .execute()
        )
        return resp.data[0] if resp.data else None

    def delete(self, prod_id: int) -> Optional[Dict]:
        # Fetch product before deletion
        resp_before = self.sb.table("products").select("*").eq("prod_id", prod_id).limit(1).execute()
        row = resp_before.data[0] if resp_before.data else None

        # Delete product
        self.sb.table("products").delete().eq("prod_id", prod_id).execute()
        return row

    def list(self, limit: int = 100, category: str | None = None) -> List[Dict]:
        q = self.sb.table("products").select("*").order("prod_id", desc=False).limit(limit)
        if category:
            q = q.eq("category", category)
        resp = q.execute()
        return resp.data or []
