# src/cli/main.py
import argparse
import json
from src.services.product_service import ProductService
from src.services.customer_service import CustomerService
from src.services.order_service import OrderService
from src.services.payment_service import PaymentService
from src.services.reporting_service import ReportingService  # New

# ---------------- SERVICES ----------------
product_service = ProductService()
customer_service = CustomerService()
order_service = OrderService()
payment_service = PaymentService()
reporting_service = ReportingService()  # New

# ---------------- PAYMENT COMMANDS ----------------
def cmd_payment_pay(args):
    try:
        result = payment_service.process_payment(args.order, args.method)
        print("Payment processed:", json.dumps(result, indent=2, default=str))
    except Exception as e:
        print("Error:", e)

def cmd_payment_refund(args):
    try:
        result = payment_service.refund_payment(args.order)
        print("Payment refunded:", json.dumps(result, indent=2, default=str))
    except Exception as e:
        print("Error:", e)

# ---------------- REPORTING COMMANDS ----------------
def cmd_report_top_products(args):
    try:
        top = reporting_service.top_selling_products(limit=5)
        print("Top 5 selling products:", json.dumps(top, indent=2, default=str))
    except Exception as e:
        print("Error:", e)

def cmd_report_revenue(args):
    try:
        revenue = reporting_service.total_revenue_last_month()
        print("Revenue last month:", revenue)
    except Exception as e:
        print("Error:", e)

def cmd_report_customer_orders(args):
    try:
        orders = reporting_service.total_orders_by_customer()
        print("Total orders by customer:", json.dumps(orders, indent=2, default=str))
    except Exception as e:
        print("Error:", e)

def cmd_report_frequent_customers(args):
    try:
        customers = reporting_service.customers_more_than_n_orders(n=2)
        print("Customers with >2 orders:", json.dumps(customers, indent=2, default=str))
    except Exception as e:
        print("Error:", e)

# ---------------- PARSER ----------------
def build_parser():
    parser = argparse.ArgumentParser(prog="retail-cli")
    sub = parser.add_subparsers(dest="cmd")

    # ... existing product, customer, order subparsers ...

    # Payment commands
    p_payment = sub.add_parser("payment", help="payment commands")
    payment_sub = p_payment.add_subparsers(dest="action")

    pay = payment_sub.add_parser("pay")
    pay.add_argument("--order", type=int, required=True)
    pay.add_argument("--method", required=True, choices=["Cash", "Card", "UPI"])
    pay.set_defaults(func=cmd_payment_pay)

    refund = payment_sub.add_parser("refund")
    refund.add_argument("--order", type=int, required=True)
    refund.set_defaults(func=cmd_payment_refund)

    # Reporting commands
    p_report = sub.add_parser("report", help="reporting commands")
    report_sub = p_report.add_subparsers(dest="action")

    top_products = report_sub.add_parser("top-products")
    top_products.set_defaults(func=cmd_report_top_products)

    revenue = report_sub.add_parser("revenue")
    revenue.set_defaults(func=cmd_report_revenue)

    cust_orders = report_sub.add_parser("customer-orders")
    cust_orders.set_defaults(func=cmd_report_customer_orders)

    frequent_cust = report_sub.add_parser("frequent-customers")
    frequent_cust.set_defaults(func=cmd_report_frequent_customers)

    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
