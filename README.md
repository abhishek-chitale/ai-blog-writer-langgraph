# 🤖 AI Blog Writer — LangGraph

AI-powered technical blog generation system using **LangGraph, LangChain, Groq, Pydantic and Streamlit**.

## Features

- Chatbot-style blog generation
- Structured blog planning
- LangGraph fan-out / fan-in workflow
- Parallel section generation
- Previous blog history
- Load previous blogs
- Markdown download
- Modular AI-engineering architecture
- Environment-based secrets
- Pytest tests

## Architecture

```text
User
  ↓
Streamlit Chat UI
  ↓
Blog Service
  ↓
Orchestrator
  ↓
Fan-out
  ├── Worker 1
  ├── Worker 2
  ├── Worker 3
  └── Worker N
  ↓
Reducer
  ↓
Final Markdown Blog
```

## Project Structure

```text
ai-blog-writer-langgraph/
├── app/
│   ├── frontend/streamlit_app.py
│   ├── graph/
│   │   ├── state.py
│   │   ├── nodes.py
│   │   ├── edges.py
│   │   └── workflow.py
│   ├── models/schemas.py
│   ├── services/
│   │   ├── llm_service.py
│   │   ├── blog_service.py
│   │   └── history_service.py
│   ├── config/settings.py
│   └── utils/file_utils.py
├── data/
├── tests/
├── notebooks/
├── screenshots/
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
├── README.md
└── LICENSE
```

## Setup

```bash
git clone https://github.com/<your-username>/ai-blog-writer-langgraph.git
cd ai-blog-writer-langgraph

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

Create `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=llama-3.3-70b-versatile
TEMPERATURE=0.8
```

## Run

```bash
python run.py
```

or:

```bash
streamlit run app/frontend/streamlit_app.py
```

## Test

```bash
pytest
```

## Future Improvements

- Research agent and web search
- Citations and fact verification
- Human-in-the-loop review
- Section-level regeneration
- Streaming
- PostgreSQL history
- Redis caching
- Authentication
- LLM evaluation
- Cost and latency monitoring
- LangSmith observability
- Docker and CI/CD
- AWS deployment
