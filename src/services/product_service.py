# src/services/product_service.py
from typing import List, Dict
from src.dao.product_dao import ProductDAO

class ProductError(Exception):
    pass

class ProductService:
    """Business logic for products."""

    def __init__(self):
        self.repo = ProductDAO()

    def add(self, name: str, sku: str, price: float,
            stock: int = 0, category: str | None = None) -> Dict:
        if price <= 0:
            raise ProductError("Price must be greater than 0")
        if self.repo.get_by_sku(sku):
            raise ProductError(f"SKU already exists: {sku}")
        return self.repo.create(name, sku, price, stock, category)

    def list(self, limit: int = 100) -> List[Dict]:
        return self.repo.list(limit)

    def update(self, prod_id: int, **fields) -> Dict:
        if "price" in fields and fields["price"] <= 0:
            raise ProductError("Price must be greater than 0")
        existing = self.repo.get_by_id(prod_id)
        if not existing:
            raise ProductError("Product not found")
        return self.repo.update(prod_id, fields)

    def delete(self, prod_id: int) -> Dict:
        existing = self.repo.get_by_id(prod_id)
        if not existing:
            raise ProductError("Product not found")
        return self.repo.delete(prod_id)

    def get_by_id(self, prod_id: int) -> Dict:
        prod = self.repo.get_by_id(prod_id)
        if not prod:
            raise ProductError(f"Product not found: {prod_id}")
        return prod

    def get_by_sku(self, sku: str) -> Dict:
        prod = self.repo.get_by_sku(sku)
        if not prod:
            raise ProductError(f"Product not found with SKU: {sku}")
        return prod

    def restock(self, prod_id: int, delta: int) -> Dict:
        if delta <= 0:
            raise ProductError("Restock amount must be positive")
        prod = self.get_by_id(prod_id)
        new_stock = prod["stock"] + delta
        return self.repo.update(prod_id, {"stock": new_stock})

    def get_low_stock(self, threshold: int = 5) -> List[Dict]:
        all_products = self.repo.list(limit=1000)
        return [p for p in all_products if p.get("stock", 0) <= threshold]
