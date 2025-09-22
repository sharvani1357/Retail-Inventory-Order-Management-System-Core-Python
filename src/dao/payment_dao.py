from typing import Optional, Dict
from src.config import SupabaseConfig
from datetime import datetime

class PaymentDAO:
    """DAO for payments table."""

    def __init__(self):
        self.sb = SupabaseConfig.get_client()

    def create_pending(self, order_id: int, amount: float) -> Dict:
        payload = {"order_id": order_id, "amount": amount, "status": "PENDING"}
        self.sb.table("payments").insert(payload).execute()
        resp = self.sb.table("payments").select("*").eq("order_id", order_id).limit(1).execute()
        return resp.data[0] if resp.data else None

    def update_payment(self, payment_id: int, fields: Dict) -> Optional[Dict]:
        self.sb.table("payments").update(fields).eq("payment_id", payment_id).execute()
        resp = self.sb.table("payments").select("*").eq("payment_id", payment_id).limit(1).execute()
        return resp.data[0] if resp.data else None

    def get_by_order(self, order_id: int) -> Optional[Dict]:
        resp = self.sb.table("payments").select("*").eq("order_id", order_id).limit(1).execute()
        return resp.data[0] if resp.data else None
