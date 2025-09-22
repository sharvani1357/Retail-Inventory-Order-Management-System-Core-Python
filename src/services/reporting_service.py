from typing import List, Dict
from src.dao.order_dao import OrderDAO
from src.dao.product_dao import ProductDAO
from src.dao.customer_dao import CustomerDAO
from datetime import datetime, timedelta

class ReportingService:
    """Reporting logic for store."""

    def __init__(self):
        self.order_repo = OrderDAO()
        self.product_repo = ProductDAO()
        self.customer_repo = CustomerDAO()

    def top_selling_products(self, top_n: int = 5) -> List[Dict]:
        all_orders = self.order_repo.get_order_items(order_id=None)  # fetch all order_items
        product_totals = {}
        for item in all_orders:
            pid = item["prod_id"]
            product_totals[pid] = product_totals.get(pid, 0) + item["quantity"]
        sorted_products = sorted(product_totals.items(), key=lambda x: x[1], reverse=True)[:top_n]
        result = []
        for pid, qty in sorted_products:
            prod = self.product_repo.get_by_id(pid)
            if prod:
                result.append({"product": prod["name"], "quantity_sold": qty})
        return result

    def total_revenue_last_month(self) -> float:
        today = datetime.utcnow()
        first_day_last_month = (today.replace(day=1) - timedelta(days=1)).replace(day=1)
        last_day_last_month = today.replace(day=1) - timedelta(days=1)
        orders = self.order_repo.list_orders_by_customer(cust_id=None)
        revenue = 0
        for o in orders:
            created_at = datetime.fromisoformat(o["created_at"])
            if first_day_last_month <= created_at <= last_day_last_month:
                revenue += o.get("total_amount", 0)
        return revenue

    def orders_per_customer(self) -> List[Dict]:
        customers = self.customer_repo.list()
        result = []
        for c in customers:
            orders = self.order_repo.list_orders_by_customer(c["cust_id"])
            result.append({"customer": c["name"], "total_orders": len(orders)})
        return result

    def frequent_customers(self, min_orders: int = 2) -> List[Dict]:
        customers = self.orders_per_customer()
        return [c for c in customers if c["total_orders"] > min_orders]
