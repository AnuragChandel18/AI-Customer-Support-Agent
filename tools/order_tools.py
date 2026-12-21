
from database.db import get_connection


def check_order(order_id: str) -> dict:
    """
    Check the details and current status of an order
    using its order ID.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE order_id = ?",
        (order_id,)
    )

    order = cursor.fetchone()
    conn.close()

    if order:
        return {
            "order_id": order["order_id"],
            "customer_id": order["customer_id"],
            "product_name": order["product_name"],
            "order_status": order["order_status"],
            "order_date": order["order_date"]
        }

    return {"error": "Order not found"}
