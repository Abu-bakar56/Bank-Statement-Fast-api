from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field 
from typing import List
from datetime import date
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os
from langchain_community.document_loaders import PyPDFLoader
import tempfile


load_dotenv()


app = FastAPI()


class Transaction(BaseModel):
    date: str = Field(..., description="Date of the transaction")
    description: str = Field(..., description="Transaction description")
    amount: float = Field(..., description="Transaction amount")
    category: str = Field(..., description="Category (e.g., deposit, withdrawal, fee, transfer)")

class StatementPeriod(BaseModel):
    start_date: date
    end_date: date

class BankStatement(BaseModel):
    account_holder: str = Field(..., description="Name of the account holder")
    account_number: str = Field(..., description="Account number")
    bank_name: str = Field(..., description="Name of the bank")
    statement_period: StatementPeriod = Field(..., description="Period of the statement")
    opening_balance: float = Field(..., ge=0, description="Opening balance")
    closing_balance: float = Field(..., ge=0, description="Closing balance")
    total_credits: float = Field(..., ge=0, description="Total deposits/credits")
    total_debits: float = Field(..., ge=0, description="Total withdrawals/debits")
    average_monthly_balance: float = Field(..., ge=0, description="Average monthly balance")
    monthly_income: float = Field(..., ge=0, description="Total monthly income")
    monthly_expense: float = Field(..., ge=0, description="Total monthly expenses")
    transactions: List[Transaction] = Field(..., description="List of transactions")
    summary: str = Field(...,description="Summary of bank statement")


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY environment variable not set")

llm = ChatGroq(model="llama3-70b-8192", api_key=GROQ_API_KEY, temperature=0.2)
structured_llm = llm.with_structured_output(BankStatement)



prompt_template = PromptTemplate.from_template("""
You are an expert financial analyst with advanced capabilities in  analysis and summarization. Below is the extracted text from a bank statement PDF. Your task is to perform a thorough analysis and provide a clear, concise, and actionable summary. Please follow these steps:

**Data Extraction**:
- Extract key information from the bank statement, including:
  - Account holder's name and account number.
  - Statement period (start and end dates).
  - Beginning and ending balances.
  - Total deposits, withdrawals, and fees (if applicable).
  - A list of all transactions, including dates, descriptions, amounts, and categories (e.g., deposits, withdrawals, fees, transfers).
- If any information is unclear or missing, note it and make reasonable assumptions, explaining your reasoning.

**Analysis**:
- Analyze the financial activity, focusing on:
  - **Income Patterns**: Identify sources of deposits (e.g., salary, freelance income, transfers) and their frequency.
  - **Spending Patterns**: Categorize withdrawals (e.g., bills, groceries, entertainment) and highlight significant or recurring expenses.
  - **Savings Trends**: Calculate the net change in balance and assess whether the account is growing, shrinking, or stable.
  - **Fees and Charges**: Identify any bank fees and their impact.
  - **Irregularities or Anomalies**: Flag unusual transactions and provide possible explanations.
  - **Cash Flow**: Summarize inflow and outflow to evaluate financial health.

**Summary**:
- Provide a concise summary (150–300 words) including:
  - Key findings (e.g., total income, major expenses, savings trends).
  - Insights into financial behavior.
  - Recommendations for improving financial health.
  - Potential concerns or red flags.

**Assumptions and Limitations**:
- State any assumptions made during analysis.
- Note limitations due to PDF format (e.g., unreadable text, missing pages).

**Output Format**:

- **Detailed Analysis**: Insights on income, spending, savings, fees, and anomalies.
- **Summary**: A concise narrative with findings and recommendations.


**Extracted PDF Text**:
{input}

Please process the bank statement data and provide the analysis and summary as described. If the data is insufficient, note the limitations and request clarification.
""")



def extract_text_with_pypdf(file_path: str) -> str:
    try:
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        return "\n".join(doc.page_content for doc in documents)
    except Exception as e:
        raise ValueError(f"Error using PyPDFLoader: {str(e)}")
    
@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Server is healthy"}



@app.post("/analyze", response_model=BankStatement)
async def analyze_bank_statement(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are accepted.")
    
    try:
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(await file.read())
            tmp_path = tmp.name

        
        pdf_text = extract_text_with_pypdf(tmp_path)
        if not pdf_text.strip():
            raise ValueError("No text extracted from the PDF.")

        
        prompt = prompt_template.format(input=pdf_text)
        result = structured_llm.invoke(prompt)

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")

