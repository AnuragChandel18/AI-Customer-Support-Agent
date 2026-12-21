
# AI Customer Support Agent

An AI-powered customer support application built using Python, FastAPI, Google Gemini API, SQLite, and Streamlit.

The application uses Gemini function calling to understand customer requests and execute Python functions to handle common customer support operations such as checking orders, answering FAQs, creating support tickets, cancelling orders, and checking refund status.

## 🚀 Live Demo

**Try the application:** [AI Customer Support Agent](https://ai-customer-support-agent-sudilcrjdrmvpnc2afghhq.streamlit.app/)

**Backend API:** [Render API Documentation](https://ai-customer-support-agent-g3ju.onrender.com/docs)

## Features

- **Order Tracking:** Check order details and current order status using an order ID.
- **FAQ Support:** Retrieve answers to frequently asked questions about delivery, returns, cancellations, and refunds.
- **Support Ticket Creation:** Create customer support tickets and store them in the database.
- **Order Cancellation:** Cancel eligible orders based on their current status.
- **Refund Status:** Check refund amount and current refund status.
- **AI Chat Interface:** Interact with the customer support agent through a Streamlit interface.
- **Gemini Function Calling:** Select and execute appropriate Python functions based on customer requests.

## Tech Stack

- Python
- FastAPI
- Google Gemini API
- SQLite
- Streamlit
- REST API
- Git and GitHub

## Project Structure

```text
AI-Customer-Support-Agent/
│
├── agent/
│   └── agent.py
│
├── database/
│   └── db.py
│
├── frontend/
│   └── app.py
│
├── tools/
│   ├── cancellation_tools.py
│   ├── faq_tools.py
│   ├── order_tools.py
│   ├── refund_tools.py
│   └── ticket_tools.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How It Works

1. The customer enters a message through the Streamlit chat interface.
2. Streamlit sends the message to the FastAPI backend.
3. FastAPI receives the request through the `/chat` endpoint.
4. The Gemini AI agent understands the customer's request and selects the appropriate Python function using function calling.
5. The selected function executes and interacts with the SQLite database when required.
6. The result is returned to Gemini.
7. Gemini generates a response and sends it back to the customer through the chat interface.

## Available Customer Support Tools

| Tool | Functionality |
|---|---|
| Check Order | Retrieves order details and status. |
| Get FAQ | Provides answers to common questions. |
| Create Ticket | Creates a customer support ticket. |
| Cancel Order | Cancels eligible orders. |
| Check Refund Status | Retrieves refund amount and status. |

## Project Team and Contribution

**Project Type:** Team Project  
**Team Size:** 3 Members

### Team Members

1. Anurag Singh Chandel
2. Shivank Singh
3. Abhishek Dubey

### My Contribution – Anurag Singh Chandel

- Developed the AI agent using Google Gemini API and implemented function calling to execute relevant customer support tools.
- Worked on SQLite database setup, table creation, and database operations for managing customer, order, refund, and support ticket information.
- Developed the FastAPI backend with a chat endpoint to handle customer requests and connect the frontend with the AI agent.

The remaining project responsibilities were shared among the other team members, including customer support tool development and Streamlit frontend development.

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/AnuragChandel18/AI-Customer-Support-Agent.git
cd AI-Customer-Support-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload or share your actual API key.

### 6. Initialize the Database

Run the following command to create the database tables and insert sample data:

```bash
python -c "from database.db import initialize_database; initialize_database()"
```

### 7. Start the FastAPI Backend

```bash
uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### 8. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

## Demo Order IDs

The application includes fictional customer and order records for testing.

| Order ID | Product | Initial Status |
|---|---|---|
| ORD101 | Laptop | Shipped |
| ORD102 | Headphones | Delivered |
| ORD103 | Keyboard | Processing |
| ORD104 | Mouse | Cancelled |

Note: Order statuses may change when cancellation operations are performed.

## Business Rules

- Only orders with Processing status can be cancelled.
- Shipped and Delivered orders cannot be cancelled.
- Refund information is retrieved from the SQLite database.
- Support tickets are stored in the SQLite database.
- Order cancellation updates the local database.

## Limitations

- Uses fictional customer and order data.
- Refund information is simulated; no actual payment processing is performed.
- Order cancellation updates the local database only.
- No real shipping or payment provider is connected.
- SQLite is used for local database storage.

## Future Improvements

- Deploy the application online.
- Improve conversation memory and error handling.
- Add persistent database hosting.
- Implement customer authentication.
- Integrate real order management and payment services.

## Author

**Anurag Singh Chandel**

- GitHub: https://github.com/AnuragChandel18
- LinkedIn: https://linkedin.com/in/anuragsinghchandel/
