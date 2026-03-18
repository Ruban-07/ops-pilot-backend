# OpsPilot

OpsPilot is a backend service designed to automate and accelerate incident triage for SREs and DevOps teams. It utilizes LLM capabilities to analyze incidents and RAG (Retrieval-Augmented Generation) to fetch the most relevant runbook to fix the issue.

## How Our Application Works

When an incident occurs, the backend processes it in the following step-by-step workflow:

1. **Incident Submission**: The user submits incident details (issue description, relevant logs, and metrics) through an API.
2. **AI Triage**: The backend sends this data (via the OpenRouter API) to a Large Language Model (`meta-llama/llama-3.1-8b-instruct:free`), which analyzes the details and responds with a concise summary, probable causes, and immediate next mitigations.
3. **Runbook Retrieval (RAG)**: The backend takes the original issue and the AI's summary and converts them into vector embeddings using a local sentence transformer. It then performs a semantic search inside **ChromaDB** to find the most relevant runbook that matches the context of the incident.
4. **Data Persistence**: The generated incident triage data along with the identified `runbook_id` is saved permanently into a **PostgreSQL** database.
5. **Response**: The frontend receives the persisted incident details, AI recommendations, and the mapped runbook details.

## Backend Explanation & Services Used

Our architecture is built efficiently using the following core technologies. Each component was chosen for its specific role:

- **FastAPI**: Used as the core web framework. Chosen for its high performance, ease of use, and native asynchronous support to serve REST APIs quickly.
- **PostgreSQL (via SQLAlchemy ORM)**: Used as the primary relational database to durably store structured data like triaged `incidents` and `runbooks` text.
- **ChromaDB**: Used as a local vector database. Crucial for the RAG implementation, it stores vector embeddings of runbooks and allows for blazingly fast semantic similarity searches against incoming incident queries.
- **Sentence-Transformers (`all-MiniLM-L6-v2`)**: Used locally to compute high-quality vector embeddings of text. We use this lightweight model to encode runbooks and incident summaries locally without incurring external API latency or costs.
- **OpenRouter API**: Used as a proxy router to communicate with LLMs. It is responsible for providing the intelligence needed to digest raw incident logs and output structured triage insights.

## How to Clone

Clone the backend repository to your local machine:

```bash
git clone https://github.com/Ruban-07/ops-pilot-backend

cd ops-pilot-backend
```

## How to Run

### 1. Prerequisites

- **Python 3.9+**
- **PostgreSQL Server** installed and running locally.
- **OpenRouter API Key** for LLM capabilities.

### 2. Setup Virtual Environment

It is recommended to use an isolated python environment:

```bash
python3 -m venv venv
source venv/bin/activate
# On Windows use: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and configure the database and LLM API:

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/opspilot
```

### 5. Initialize the Databases

Run the seed script. This automatically creates the PostgreSQL tables and populates both PostgreSQL and ChromaDB with initial internal runbooks:

```bash
python seed_runbooks.py
```

### 6. Start the Server

Start the FastAPI backend server utilizing `uvicorn`:

```bash
uvicorn app.main:app --reload
```

The server will run at `http://127.0.0.1:8000`.
API interactive documentation (Swagger UI) is available at `http://127.0.0.1:8000/docs`.
