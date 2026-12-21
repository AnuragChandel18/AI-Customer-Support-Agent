
faq_data = {
    "return_policy": "Products can be returned within 7 days of delivery.",
    "delivery": "Standard delivery usually takes 3-5 business days.",
    "cancellation": "Orders can be cancelled before they are shipped.",
    "refund": "Refunds usually take 5-7 business days after approval."
}


def get_faq(topic: str) -> dict:
    """
    Retrieve frequently asked questions about
    return policy, delivery, cancellation, and refunds.
    """

    answer = faq_data.get(topic)

    if answer:
        return {
            "topic": topic,
            "answer": answer
        }

    return {"error": "FAQ not found"}
