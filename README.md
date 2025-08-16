# 📊 Bank Statement Analyzer API

A FastAPI-based application that analyzes **bank statement PDFs** using **LangChain + Groq LLMs**.  
It extracts structured financial data, categorizes transactions, and generates detailed insights into **income, expenses, savings trends, and financial health**.

---

## 🚀 Features

- Upload and analyze **bank statement PDFs**
- Extracts:
  - Account holder, account number, and bank details
  - Statement period (start and end dates)
  - Opening and closing balances
  - Total deposits (credits) and withdrawals (debits)
  - List of transactions with:
    - Date
    - Description
    - Amount
    - Category (deposit, withdrawal, transfer, fee, etc.)
- Provides:
  - **Income and spending patterns**
  - **Savings and cash flow trends**
  - **Bank fees and anomalies**
  - **Concise summary (150–300 words)**
- JSON structured output for easy integration
- Health check endpoint

---

## 🛠️ Tech Stack

- **FastAPI** – Web framework for building APIs
- **LangChain + Groq LLM (llama3-70b-8192)** – For financial analysis and summarization
- **Pydantic** – Data validation and structured models
- **PyPDFLoader (LangChain Community)** – PDF text extraction
- **dotenv** – Environment variable management
- **tempfile** – Secure handling of uploaded PDFs

---

## 📂 Project Structure

```

.
├── main.py                  # FastAPI application
├── requirements.txt         # Dependencies
├── .env                     # Environment variables (GROQ\_API\_KEY)
└── README.md                # Project documentation

````

---

## ⚙️ Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/bank-statement-analyzer.git
   cd bank-statement-analyzer


2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

---

## ▶️ Usage

1. **Run the FastAPI server**

   ```bash
   uvicorn main:app --reload
   ```

2. **Check health**

   Visit [http://localhost:8000/health](http://localhost:8000/health)

   ```json
   {
     "status": "ok",
     "message": "Server is healthy"
   }
   ```

3. **Analyze a PDF**

   Use the `/analyze` endpoint with a **PDF file upload**:

   ```bash
   curl -X POST "http://localhost:8000/analyze" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@sample_statement.pdf"
   ```

   **Response Example:**

   ```json
   {
     "account_holder": "John Doe",
     "account_number": "123456789",
     "bank_name": "ABC Bank",
     "statement_period": {
       "start_date": "2024-01-01",
       "end_date": "2024-01-31"
     },
     "opening_balance": 5000.0,
     "closing_balance": 7500.0,
     "total_credits": 3000.0,
     "total_debits": 500.0,
     "average_monthly_balance": 6250.0,
     "monthly_income": 3000.0,
     "monthly_expense": 500.0,
     "transactions": [
       {
         "date": "2024-01-05",
         "description": "Salary Payment",
         "amount": 3000.0,
         "category": "deposit"
       },
       {
         "date": "2024-01-10",
         "description": "Electricity Bill",
         "amount": 200.0,
         "category": "withdrawal"
       }
     ],
     "summary": "The account shows healthy financial activity with regular income..."
   }
   ```

---

## 📌 API Endpoints

* **GET** `/health` → Health check
* **POST** `/analyze` → Upload and analyze a bank statement PDF

---

## 🔒 Environment Variables

| Variable       | Description                     |
| -------------- | ------------------------------- |
| `GROQ_API_KEY` | API key for Groq LLM (required) |

---

## 📝 Example Workflow

1. Upload a **bank statement PDF**
2. Extracted and analyzed financial data returned as **structured JSON**
3. Summary and insights provided for **financial health evaluation**

---

## 🧑‍💻 Author

Developed by **Muhammad Abubakar**
📌 Focused on AI, FastAPI, and financial data analysis.

---

## 📜 License

This project is licensed under the MIT License.

