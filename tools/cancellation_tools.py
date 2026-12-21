
from database.db import get_connection


def cancel_order(order_id: str) -> dict:
    """
    Cancel an order only if its current status is Processing.
    Shipped and Delivered orders cannot be cancelled.
    Requires the order ID.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE order_id = ?",
        (order_id,)
    )

    order = cursor.fetchone()

    if not order:
        conn.close()
        return {"error": "Order not found"}

    if order["order_status"] != "Processing":
        current_status = order["order_status"]
        conn.close()

        return {
            "error": f"Order cannot be cancelled because its status is {current_status}"
        }

    cursor.execute(
        """
        UPDATE orders
        SET order_status = ?
        WHERE order_id = ?
        """,
        ("Cancelled", order_id)
    )

    conn.commit()
    conn.close()

    return {
        "message": "Order cancelled successfully",
        "order_id": order_id,
        "status": "Cancelled"
    }
