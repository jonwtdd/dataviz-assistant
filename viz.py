import os
import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)

CHART_PROMPT = PromptTemplate.from_template("""
You are a data visualization expert. Given a question and the columns of a dataframe, decide the best chart type and which columns to use.

Question: {question}
Columns: {columns}

Respond in this exact format with no extra text:
CHART_TYPE: <bar|line|pie|scatter>
X_COLUMN: <column name>
Y_COLUMN: <column name>
TITLE: <chart title>
""")

def suggest_chart(question: str, columns: list):
    chain = CHART_PROMPT | llm
    response = chain.invoke({
        "question": question,
        "columns": ", ".join(columns)
    })
    lines = response.content.strip().split("\n")
    config = {}
    for line in lines:
        if ":" in line:
            key, val = line.split(":", 1)
            config[key.strip()] = val.strip()
    return config

def generate_chart(df: pd.DataFrame, config: dict) -> str:
    chart_type = config.get("CHART_TYPE", "bar")
    x_col = config.get("X_COLUMN")
    y_col = config.get("Y_COLUMN")
    title = config.get("TITLE", "Chart")

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(10, 5))

    if chart_type == "bar":
        sns.barplot(data=df, x=x_col, y=y_col, hue=x_col, ax=ax, palette="Blues_d", legend=False)
    elif chart_type == "line":
        sns.lineplot(data=df, x=x_col, y=y_col, ax=ax, marker="o")
    elif chart_type == "pie":
        ax.pie(df[y_col], labels=df[x_col], autopct="%1.1f%%", startangle=140)
    elif chart_type == "scatter":
        sns.scatterplot(data=df, x=x_col, y=y_col, ax=ax)

    ax.set_title(title, fontsize=14, fontweight="bold")
    if chart_type != "pie":
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=150)
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")
