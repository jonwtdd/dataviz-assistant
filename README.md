# DataViz AI Assistant

An AI-powered data visualization tool that lets analysts query a PostgreSQL database using plain English and instantly generates charts and insights.

## What it does

- Type a natural language question about your sales data
- LangChain + GPT-3.5 translates it into a valid SQL query
- The query runs against a live PostgreSQL database
- A chart is automatically generated and rendered alongside the raw data table

## Tech stack

- **Python** — core language
- **LangChain + OpenAI GPT-3.5** — natural language to SQL translation
- **PostgreSQL** — data storage and querying
- **Flask** — REST API backend
- **Matplotlib + Seaborn** — chart generation
- **Docker + Docker Compose** — containerized deployment

## Getting started

### Prerequisites
- Docker Desktop
- OpenAI API key

### Setup

1. Clone the repo
```bash
   git clone https://github.com/yourusername/dataviz-assistant.git
   cd dataviz-assistant
```

2. Create your `.env` file
```bash
   cp .env.example .env
```
   Add your OpenAI API key to `.env`

3. Start the app
```bash
   docker compose up --build
```

4. Open `http://localhost:5001` in your browser

The database is automatically seeded with 500 rows of sample financial/sales data on startup.

## Example questions to try

- "What is the total revenue by region?"
- "Show me the monthly revenue trend"
- "Who are the top sales reps by revenue?"
- "How does revenue break down by customer type?"
- "What is the best performing product?"

## Project structure
```
dataviz-assistant/
├── app.py          # Flask API
├── chain.py        # LangChain SQL generation
├── viz.py          # Chart generation
├── seed.py         # Database seeding
├── templates/
│   └── index.html  # Frontend
├── Dockerfile
├── docker-compose.yml
└── .env.example
```
