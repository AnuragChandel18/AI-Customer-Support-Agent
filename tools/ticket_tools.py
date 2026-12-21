
from database.db import get_connection


def create_ticket(customer_id: int, issue: str) -> dict:
    """
    Create a support ticket for a customer.
    Requires the customer's ID and complaint description.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT customer_id FROM customers WHERE customer_id = ?",
        (customer_id,)
    )

    customer = cursor.fetchone()

    if not customer:
        conn.close()
        return {"error": "Customer not found"}

    cursor.execute(
        """
        INSERT INTO support_tickets (customer_id, issue)
        VALUES (?, ?)
        """,
        (customer_id, issue)
    )

    ticket_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return {
        "message": "Support ticket created successfully",
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "issue": issue,
        "status": "Open"
    }
