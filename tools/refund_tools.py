
from database.db import get_connection


def check_refund_status(order_id: str) -> dict:
    """
    Check the refund amount and current refund status
    using the order ID.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM refunds WHERE order_id = ?",
        (order_id,)
    )

    refund = cursor.fetchone()
    conn.close()

    if not refund:
        return {"error": "Refund record not found"}

    return {
        "refund_id": refund["refund_id"],
        "order_id": refund["order_id"],
        "refund_amount": refund["refund_amount"],
        "refund_status": refund["refund_status"]
    }
