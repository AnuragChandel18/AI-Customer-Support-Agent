
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools.order_tools import check_order
from tools.faq_tools import get_faq
from tools.ticket_tools import create_ticket
from tools.cancellation_tools import cancel_order
from tools.refund_tools import check_refund_status


# Load API key
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path, override=True)

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"


# Available Python functions
available_functions = {
    "check_order": check_order,
    "get_faq": get_faq,
    "create_ticket": create_ticket,
    "cancel_order": cancel_order,
    "check_refund_status": check_refund_status
}


# Gemini function declarations
function_schemas = [
    {
        "name": "check_order",
        "description": "Check order details and current status using order ID.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "order_id": {"type": "STRING"}
            },
            "required": ["order_id"]
        }
    },
    {
        "name": "get_faq",
        "description": "Answer questions about return policy, delivery, cancellation, and refunds.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "topic": {"type": "STRING"}
            },
            "required": ["topic"]
        }
    },
    {
        "name": "create_ticket",
        "description": "Create a support ticket for a customer complaint.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "customer_id": {"type": "INTEGER"},
                "issue": {"type": "STRING"}
            },
            "required": ["customer_id", "issue"]
        }
    },
    {
        "name": "cancel_order",
        "description": "Cancel an order only if its status is Processing. Shipped and Delivered orders cannot be cancelled.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "order_id": {"type": "STRING"}
            },
            "required": ["order_id"]
        }
    },
    {
        "name": "check_refund_status",
        "description": "Check refund amount and status using order ID.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "order_id": {"type": "STRING"}
            },
            "required": ["order_id"]
        }
    }
]

support_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(**schema)
        for schema in function_schemas
    ]
)


# Convert conversation history into Gemini format
def build_history(history, user_message):

    contents = []

    for message in history[-10:]:
        role = "model" if message["role"] == "assistant" else "user"

        contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=message["content"])]
            )
        )

    contents.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_message)]
        )
    )

    return contents


# Execute Gemini-selected function
def execute_function(function_call):

    function = available_functions.get(function_call.name)

    if not function:
        return {"error": "Function not found"}

    return function(**function_call.args)


# Format special responses
def format_response(function_name, result):

    if "error" in result:
        return result["error"]

    if function_name == "create_ticket":
        return (
            "Your support ticket has been created successfully!\n\n"
            f"Ticket ID: {result['ticket_id']}\n"
            f"Status: {result['status']}\n"
            f"Issue: {result['issue']}"
        )

    if function_name == "check_refund_status":
        return (
            f"Refund details for order {result['order_id']}:\n\n"
            f"Refund Amount: ₹{result['refund_amount']:,.2f}\n"
            f"Refund Status: {result['refund_status']}\n"
            f"Refund ID: {result['refund_id']}"
        )

    return None


# Main agent function
def chat_with_agent(user_message, history=None):

    history = history or []
    contents = build_history(history, user_message)

    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(tools=[support_tool])
    )

    if not response.function_calls:
        return response.text

    function_call = response.function_calls[0]
    result = execute_function(function_call)

    # Return formatted ticket/refund responses
    formatted = format_response(function_call.name, result)

    if formatted is not None:
        return formatted

    # Send other tool results back to Gemini
    function_response = types.Content(
        role="user",
        parts=[
            types.Part.from_function_response(
                name=function_call.name,
                response={"result": result}
            )
        ]
    )

    contents.extend([
        response.candidates[0].content,
        function_response
    ])

    final_response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(tools=[support_tool])
    )

    return final_response.text
