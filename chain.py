import os
import re
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from sqlalchemy import create_engine, text
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))

SCHEMA = """
Table: sales
Columns:
- date (date): the transaction date
- region (text): North, South, East, West
- product (text): Analytics Pro, DataSync, CloudVault, InsightEngine, StreamLine
- sales_rep (text): Alice, Bob, Carol, David, Emma, Frank
- revenue (numeric): transaction revenue in dollars
- units_sold (integer): number of units sold
- discount_pct (numeric): discount percentage between 0 and 0.3
- customer_type (text): Enterprise, SMB, Startup
"""

PROMPT = PromptTemplate.from_template("""
You are a PostgreSQL expert. Given the following table schema, write a single valid SQL SELECT query to answer the user's question.
Return ONLY the SQL query with no explanation, no markdown, no backticks.

Schema:
{schema}

Question: {question}

SQL:
""")

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)

def get_sql_and_data(question: str):
    chain = PROMPT | llm
    response = chain.invoke({"schema": SCHEMA, "question": question})
    sql = response.content.strip()
    sql = re.sub(r"```sql|```", "", sql).strip()

    with engine.connect() as conn:
        result = conn.execute(text(sql))
        rows = result.fetchall()
        columns = list(result.keys())

    df = pd.DataFrame(rows, columns=columns)
    return sql, df

if __name__ == "__main__":
    sql, df = get_sql_and_data("What is the total revenue by region?")
    print("Generated SQL:")
    print(sql)
    print("\nResults:")
    print(df)
