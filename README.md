🧠 AI-First CRM – HCP Interaction Module

An AI-powered Customer Relationship Management (CRM) system designed for pharmaceutical field representatives to efficiently log and manage interactions with Healthcare Professionals (HCPs).

This project demonstrates an AI-first approach by integrating LangGraph agents and LLMs (Groq – gemma2-9b-it) to automate data capture, generate insights, and recommend next actions.

🚀 Key Features
📝 Dual Interaction Mode
Structured Form-based input
Conversational AI Chat interface
🤖 AI-Powered Capabilities
Automatic interaction summarization
Sentiment detection
Smart follow-up suggestions
Next Best Action recommendations
🧩 LangGraph Agent Integration
Dynamic tool selection based on user intent
Modular and extensible architecture
🏗️ Tech Stack
Frontend
React (Vite)
Redux Toolkit
Google Inter Font
Backend
FastAPI
SQLModel (ORM)
LangGraph (AI Agent Framework)
Groq API (LLM - llama-3.3-70b-versatile)
Database
PostgreSQL / MySQL
Environment & Config
uv (Python project manager)
pydantic-settings for environment configuration
📁 Project Structure
project-root/
│
├── backend/
│   ├── agent/          # LangGraph agent & tools
│   ├── api/          # api end points
│   ├── alembic/          #alembic migrations
│   ├── models/         # SQLModel schemas (HCP, Interaction)
│   ├── core/           # Config (pydantic_settings) and db
│   ├── main.py         # FastAPI entry point
│   └── .env            # Environment variables
│
├── frontend/
│   ├── src/            # React components + Redux
│   ├── public/
│   └── package.json
│
└── README.md
⚙️ Backend Setup
1. Navigate to backend
cd backend
2. Create .env file

Create a .env file inside backend/:

DATABASE_URL=postgresql://username:password@localhost:5432/your_db
GROQ_API_KEY=your_groq_api_key

Replace with your actual database credentials and Groq API key.

3. Install dependencies (using uv)
uv sync
4. Run the backend server
uv run uvicorn main:app --reload

5. run alembic migrations 

Server will be available at:

http://127.0.0.1:8000
⚛️ Frontend Setup
1. Navigate to frontend
cd frontend
2. Install dependencies
npm install
3. Run development server
npm run dev

Frontend will run at:

http://localhost:5173
🔗 API Configuration

Ensure frontend API calls point to:

http://127.0.0.1:8000

(Optional) Configure proxy in vite.config.js if needed.

🤖 LangGraph AI Agent

The system uses a LangGraph agent to intelligently orchestrate tools:

🔧 Tools Implemented
Log Interaction
Stores structured interaction data into the database
Edit Interaction
Updates existing interaction records
Summarize Interaction
Converts raw conversational input into structured CRM data using LLM
HCP Insights
Retrieves doctor profile and contextual information
Next Best Action
Suggests follow-up actions based on past interactions and HCP profile
🧪 Example Workflow
Input (Chat Mode)
I met Dr. Sharma today. We discussed diabetes drugs.
He seemed interested. Follow up next week.
AI Output
Topics Discussed: Diabetes drugs
Sentiment: Positive
Outcome: Doctor showed interest
Follow-up: Schedule follow-up next week
⚠️ Troubleshooting
Uvicorn not running
python -m uvicorn main:app --reload
Port already in use
uvicorn main:app --port 8001
Environment variables not loading
Ensure .env file exists in backend/
Check pydantic_settings configuration
