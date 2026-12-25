# GTM Agent — Product & Engineering Roadmap

This roadmap outlines the end-to-end build plan for the **GTM Agent**, starting with a focused **V1 creator research tool** (TikTok & YouTube) and evolving into a multi-user platform (**V2**) and a general-purpose **Go-To-Market research agent**.

> **Team Assumptions:** 2 full-time developers (**Dev A** focusing on backend/pipeline, **Dev B** focusing on frontend/parsing) with ~2 hours/week of senior review. *(If working part-time, double the timelines.)*

---

## 🎯 North Star & Success Criteria

### V1 Exit Criteria (Gate to start V2)
- **Relevance:** At least 7 of the top 10 results are creators the user would actually contact or save.
- **Accuracy:** **Zero** wrong follower counts shown as verified.
- **Speed:** A full search finishes in under 2 minutes.
- **Cost:** Under **$0.30** per search.
- **Adoption:** First user returns organically for 3+ searches per week.

### V2 Exit Criteria
- **Relevance:** Precision@10 $\ge$ 8 on the internal eval set.
- **Adoption:** 3+ different users running searches each week.
- **Reliability:** Zero runs lost on server restart.
- **Cost:** Under **$0.60** per search.

---

## 🚀 Phase 1: V1 — Creator Research MVP (Weeks 1–6)

**Goal:** Deliver the smallest genuinely useful tool that goes from a plain-English brief (e.g., *"finance TikTok creators similar to @example, under 100k, US, no crypto"*) to a ranked, source-labeled shortlist with CSV export.

### Week 1: A Thin Slice That Works (Deploy Early)
- **Both:** Set up repo structure (`backend/`, `frontend/`, `docker-compose.yml`, `.env.example`), align on API contracts, and configure `.gitignore` for secrets.
- **Dev A:** Set up FastAPI + SQLite (`runs`, `events`, `candidates`, `feedback` tables), implement create-run and read-run endpoints returning mock data.
- **Dev B:** Build the 3 core screens (Login, New Search, Run Page) in a dark, dense UI wired to the mock API.
- **Milestone:** One person can log in on the **deployed server**, submit a brief, and view mock results.

### Week 2: Real Search & URL Normalization
- **Dev A:** Build Exa client, LLM query-writing step (4 queries/platform), background job execution, and `events` logging.
- **Dev B:** Build standard-library URL/handle parser with unit tests (TikTok, YouTube, short links, edge cases), frontend progress polling (1.5s interval), and collect **20 real TikTok profile pages** as test fixtures.
- **Milestone:** Submitting a brief returns real, deduplicated creator profiles from both TikTok and YouTube.

### Week 3: Real Numbers & Source Attribution
- **Dev A:** Integrate YouTube Data API (`channels.list`), handle/channel-ID deduplication & merging, and implement clean error logging (stripping API keys).
- **Dev B:** Build TikTok follower/likes parser (cutting off at "Suggested accounts", handling `K`/`M` formats, returning `unknown` when ambiguous) and render results rows with strict source labels (`youtube api` with checkmark, `from page`, `unknown`).
- **Milestone:** TikTok parser achieves **zero wrong numbers** across all 20 fixture pages (`unknown` is acceptable; wrong is not).

### Week 4: Scoring, References & Edge States
- **Dev A:** Implement brief-to-filters extraction, batched LLM scoring (10 candidates/batch, strict ID & 1–10 score validation with 1 retry, no follower counts passed to model).
- **Dev B:** Implement "similar to" reference handling, seed profile card, and purposeful UI states (loading, zero results, partial results, failed runs, mid-run refresh).
- **Milestone:** A "similar to" brief runs end-to-end, accurately profiles the reference, and excludes the reference account from final results.

### Week 5: Post-Run Controls, Feedback & Limits
- **Dev A:** Build `POST /api/runs/{id}/select` (re-filter saved candidates with zero LLM cost), feedback endpoint, CSV export, rate limits (2 concurrent runs, 30/day, 2000-char prompt limit), and per-run cost tracking.
- **Dev B:** Add editable filter chips (follower range, max results) that persist on saved runs, thumbs up/down with reason, saved runs sidebar, delete run button, and CSV export button.
- **Milestone:** A saved run can be re-filtered twice, refreshed, and reopened the next day with no state lost.

### Week 6: Hardening & User Testing (No New Features)
- **Both:** Run 10 real briefs with the target user, fix the highest-impact bugs, run failure/restart recovery tests (marking interrupted runs as `failed` on startup), set up SQLite backups, add daily 30-day YouTube data cleanup job, and finalize `README.md`.
- **Milestone:** All V1 exit criteria pass.

> **⚠️ V1 Scope-Cutting Order (if behind schedule):**
> 1. Cut saved-run UI polish
> 2. Cut thumbs-up/down UI
> 3. Cut seed profile card
>
> **Never cut:** Follower-number tests, error handling, or password/cookie authentication.

---

## 📈 Phase 2: V2 — Better Lists, Control & Multi-User (Weeks 7–12)

**Entry Gate:** Only begin V2 after V1 passes all exit criteria and is actively used every week.

### Week 7 (V2 Week 1): Evaluation Harness & Multi-Round Search
- **Eval Set (Dev A):** Convert V1 thumbs-up/down feedback into a repeatable benchmark suite that outputs **Precision@10** in one command. *Rule: No prompt or model change ships without a before/after eval score.*
- **Better Search — Part 1 (Dev A):** Begin implementing a code-controlled second search round (model reviews Round 1 results and generates up to 2 refined queries/platform).

### Week 8 (V2 Week 2): Complete Multi-Round Search
- **Better Search — Part 2 (Dev A):** Finish and benchmark Round 2 search.
- **Milestone:** Precision@10 improves *or* 30%+ more strong candidates are found for under $0.20 extra per run.

### Week 9 (V2 Week 3): Embeddings & Natural-Language Follow-Ups
- **Better "Similar To" (Both):** Add vector embeddings comparing each candidate to the seed profile as a ranking signal. Keep only if it beats V1 on the eval set.
- **Plain-Text Follow-Ups (Dev B):** Support follow-up prompts that either re-filter instantly (*"same but under 50k"*) or spawn a child run (*"now do fitness"*), clearly showing the user which action will occur before spending money.

### Week 10 (V2 Week 4): Paid Data Verification & Instagram
- **Instagram & TikTok Verification (Dev A):** Evaluate terms and pricing for a paid creator data provider. Integrate behind a swappable interface and verify only the **top 30** candidates per run. *(Instagram remains disabled until a compliant provider is integrated.)*

### Week 11 (V2 Week 5): Multi-User, Postgres & Job Queue
- **Backend (Dev A):** Migrate from SQLite to PostgreSQL, introduce a persistent job queue (so server restarts never drop runs), and implement per-user limits.
- **Frontend (Dev B):** Build email login, team workspaces, and private runs.

### Week 12 (V2 Week 6): Live Streaming & Workflow Polish
- **Live Progress & Polish (Dev B):** Replace polling with streaming progress updates; add run comparison view, creator notes, saved lists, and Google Sheets export.
- **Milestone:** All V2 exit criteria pass.

---

## 🌐 Phase 3: Beyond V2 — The General-Purpose GTM Agent

Once the core agent loop (*search → parse/verify → evaluate → iterate → structure*) is battle-tested on creator discovery, expand the platform into broader Go-To-Market research workflows:
- **Market & Niche Research:** Automated synthesis of market data, trends, and audience pain points for a product.
- **Competitor Intelligence:** Discovering and tracking existing competitors, positioning, and pricing.
- **Partnership & Collab Discovery:** Identifying strategic startup collaborations, newsletters, podcasts, and distribution channels.

---

## 🛡️ Ongoing Compliance & Security Gates
- **Secrets & Auth:** Keys strictly in `.env` (gitignored from commit #1); `HttpOnly`, `Secure`, `SameSite` cookies; login rate-limited to 5 attempts/minute.
- **YouTube Policy Compliance:** Never store non-owner YouTube data past 30 days (enforced via daily job); never compute derived ratios or mix YouTube counts into LLM scores; **complete a formal legal/policy review before selling to external customers**.
- **Privacy:** Store only public business-related creator data, provide a delete-run action, and honor creator data-deletion requests.