# src/services/payment_service.py
from typing import Dict
from src.dao.payment_dao import PaymentDAO
from src.services.order_service import OrderService

class PaymentError(Exception):
    pass

class PaymentService:
    """Business logic for payments."""

    def __init__(self):
        self.repo = PaymentDAO()
        self.order_service = OrderService()

    def create_pending_payment(self, order_id: int, amount: float) -> Dict:
        """Create a pending payment when order is created."""
        return self.repo.create_payment(order_id, amount, status="PENDING")

    def process_payment(self, order_id: int, method: str) -> Dict:
        """Mark payment as PAID and complete the order."""
        payment = self.repo.get_payment_by_order(order_id)
        if not payment:
            raise PaymentError("Payment record not found")
        if payment["status"] != "PENDING":
            raise PaymentError(f"Payment already processed: {payment['status']}")
        updated = self.repo.update_payment(order_id, method=method, status="PAID")
        # Complete the order
        self.order_service.complete_order(order_id)
        return updated

    def refund_payment(self, order_id: int) -> Dict:
        """Refund a payment when order is cancelled."""
        payment = self.repo.get_payment_by_order(order_id)
        if not payment:
            raise PaymentError("Payment record not found")
        if payment["status"] != "PAID":
            raise PaymentError(f"Cannot refund payment with status: {payment['status']}")
        return self.repo.update_payment(order_id, status="REFUNDED")
