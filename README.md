# ClauseLens - AI Contract Intelligence

ClauseLens is an agentic AI powered application that instantly analyzes contracts for risks, extracts obligations, and generates negotiation strategies. It uses a sophisticated multi-agent architecture to break down legal text into structured insights.

![ClauseLens Dashboard](https://via.placeholder.com/800x400?text=ClauseLens+Dashboard+Preview)

## ✨ Features

- **Smart Extraction**: Automatically identifies Parties, Roles (Buyer/Vendor), and Effective Dates.
- **Risk Detection**: Flags high-risk clauses (Indemnity, Liability, Termination) based on your specific role.
- **Obligation Tracking**: Extracts specific "Must Do" actions with due dates and owners.
- **Negotiation Pack**: Generates "Ask", "Fallback", and "Walk-away" positions for every risk.
- **Q&A Agent**: Chat directly with the contract to ask specific questions.
- **Compare Mode**: Upload two versions to see a semantic diff of risks and obligations.

## 🚀 Getting Started

You can run ClauseLens using Docker (Recommended) or manually.

### Prerequisites
- [Docker & Docker Compose](https://www.docker.com/products/docker-desktop/)
- **OpenRouter API Key**: Required for the LLM agents.

### Option 1: Docker (Fastest)

1.  **Clone & Configure**
    ```bash
    git clone https://github.com/yourusername/clauselens.git
    cd clauselens
    
    # Create .env file (or rename .env.example)
    echo "OPENROUTER_API_KEY=sk-or-your-key-here" > .env
    ```

2.  **Run**
    ```bash
    docker-compose up --build
    ```

3.  **Access**
    - Web App: [http://localhost:3000](http://localhost:3000)
    - API Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### Option 2: Manual Setup

**Backend (API)**
```bash
cd apps/api
python -m venv venv
# Windows
.\venv\Scripts\activate 
# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt

# Run server
# Configure environment variables first (set OPENROUTER_API_KEY)
uvicorn app.main:app --reload --port 8000
```

**Frontend (Web)**
```bash
cd apps/web
npm install
# Connect to local API
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
npm run dev
```

## 🛠️ Tech Stack

- **Frontend**: Next.js 14, Tailwind CSS, shadcn/ui, Lucide Icons.
- **Backend**: FastAPI, PydanticAI (Agent Framework), SQLAlchemy.
- **Database**: PostgreSQL (Dockerized) / SQLite (Local fallback).
- **AI Models**: OpenRouter (Xiaomi Mimo v2 / Mistral).

## ⚠️ Troubleshooting

- **Socket Hang Up / Connection Error**: 
  - Ensure the API is running on port 8000.
  - The frontend is configured to communicate directly with `localhost:8000` to avoid proxy timeouts.
  - Check browser console for CORS errors (CORS is enabled for localhost:3000).

## 📄 License

MIT License.
