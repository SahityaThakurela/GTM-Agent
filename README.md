# Go-To-Market (GTM) Agent

Current Folder Structure: 

```text
gtm-agent/
├── backend/
│   ├── app/
│   │   ├── api/                  # [NEW] Your FastAPI routes (keeps main.py clean)
│   │   │   ├── __init__.py
│   │   │   ├── auth.py           # Login, cookie auth, rate limits
│   │   │   └── runs.py           # POST /runs, GET /runs/{id}, /select, /feedback, CSV
│   │   ├── db/                   # [EXPANDED from db.py] Your SQLite layer
│   │   │   ├── __init__.py
│   │   │   ├── database.py       # Connection & table init (runs, events, candidates, feedback)
│   │   │   └── queries.py        # Clean CRUD functions called by routes & pipeline
│   │   ├── clients/              # [KEEP] Low-level external API wrappers
│   │   │   ├── __init__.py
│   │   │   ├── exa.py            # Exa search client
│   │   │   ├── youtube.py        # YouTube Data API client
│   │   │   └── llm.py            # OpenRouter / LLM wrapper + cost tracking
│   │   ├── tools/                # [KEEP] Parsers & agent-callable tools
│   │   │   ├── __init__.py
│   │   │   ├── url_parser.py     # TikTok/YouTube handle & URL normalization
│   │   │   └── tiktok_parser.py  # Follower/likes extraction (zero wrong numbers)
│   │   ├── agent/                # [REPLACES steps/ + pipeline.py] Aarushi's zone
│   │   │   ├── __init__.py
│   │   │   ├── pipeline.py       # Main orchestrator loop (called in BackgroundTasks)
│   │   │   ├── guardrails.py     # Pydantic validation, retries, stripping follower counts
│   │   │   └── prompts.py        # System prompts for query-writing & batch scoring
│   │   ├── __init__.py
│   │   ├── config.py             # Env vars & settings (Pydantic BaseSettings)
│   │   ├── schemas.py            # [SHARED CONTRACT] Pydantic models for API, tools & agent
│   │   └── main.py               # FastAPI app init, CORS, startup recovery, router mounts
│   ├── tests/                    # [MOVED inside backend/] Clean pytest imports
│   │   ├── fixtures/             # 20 real TikTok profile pages + mock API JSONs
│   │   ├── test_parsers.py
│   │   └── test_api.py
│   ├── Dockerfile                # [NEW] Needed for docker-compose & early deploy
│   └── requirements.txt          # [NEW] FastAPI, uvicorn, pydantic, httpx, pytest, etc.
├── frontend/
│   ├── app/
│   ├── components/
│   └── lib/
├── .env.example
├── .gitignore
├── README.md
├── docker-compose.yml
└── roadmap.md
```