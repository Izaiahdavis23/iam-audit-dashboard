# CLAUDE.md: Zay's Full-Stack Interview Prep + IAM Audit Dashboard

Drop this file in the root of the project folder. Claude Code reads it automatically at the start of a session.

## Who I am and what's happening
- **Izaiah "Zay" Davis**: B.S. Cybersecurity Technology (UMGC), CompTIA Security+, two internships at EverWatch (Booz Allen Hamilton) writing Python services, RAG/LLM agent tooling and AWS pipelines.
- **Interview:** Monday, Dec 7, 2026, with the team lead for **Associate Software Engineer – Full Stack Developer at Franklin Templeton** (Baltimore, hybrid 3 days/week, $100.4K–$118.2K + bonus, appears to be permanent full-time).
- **Study journal:** Full Stack Field Journal: https://claude.ai/artifact/XmB2prUjwVeJn3jJi5e352 (Notes / Vocab / Interview Lines / 6-Day Plan)

## What the role wants (keep every lesson tied to this)
- **Front end:** React.js, JavaScript/TypeScript, HTML, CSS; reusable, responsive, accessible components
- **Backend:** REST APIs in Python, Java/Spring Boot or Node.js; integrating enterprise APIs
- **Database:** SQL, relational databases
- **Auth:** OAuth 2.0, OIDC, Okta
- **Shipping:** automated testing, Git, CI/CD (GitLab), Docker, AWS, monitoring (CloudWatch/Datadog)
- **Preferred:** AI coding assistants, agentic AI, Agile, demos to non-technical people

**My gaps:** React/JS/TS (biggest), OAuth/OIDC/Okta hands-on, automated tests, Java/Spring (talk-level only, don't build).

---

## HOW TO TEACH ME (follow this every time)
1. **ELI5 first**, using the **restaurant analogy**:
   - Front end = dining room · Backend = kitchen · Database = walk-in fridge · API = waiter
   - Auth = bouncer (Okta) + wristband (token) · Tests = tasting the food · Docker = food truck · CI/CD = robot health inspector · Monitoring = kitchen cameras
2. **Then the real terms**, one short paragraph.
3. **Then a code example**: small, runnable, commented line by line in plain English. Always show the example; I learn by seeing it.
4. **Connect it:** say which layer it lives in and how it talks to the layer next to it.
5. **Interview line:** one or two sentences I can say out loud.
6. **Memory hook:** one short phrase.
7. Before writing code for me, explain the step. Let me type it when it's practice; review what I wrote. Quiz me at the end of each session (3–5 questions).

---

## TASK 1: Break down every resume project as an associate full-stack engineer
For each project below: ELI5 it with the restaurant, map it to **front end / backend / database / auth / shipping**, show **how the pieces connect** (draw a small ASCII diagram), then build a **small illustrative example** in `examples/<project>/` that shows the core idea. Label examples clearly as teaching recreations, not my original internship code. Finish each with a 60-second interview story (problem → what I built → result) and the job requirement it proves.

### 1. AI Sensemaking Platform (team of 10, Summer 2025)
- **What it was:** analysts ask plain-English questions about news/social data and get a generated narrative with its supporting documents.
- **Layers:** Front end = Streamlit UI · Backend = FastAPI services (RAG/MCP API + proxy client), an LLM router sending queries to tool-using agents (entity recognition, sentiment, geolocation) built with LangGraph, DeepSeek R1 run locally, traced in LangSmith · Database = PostgreSQL (structured) + ChromaDB with Sentence Transformers (semantic search).
- **ELI5 hook:** the customer asks the waiter a question; the head chef (router) sends it to specialist cooks (agents), who pull ingredients from two fridges: the labeled cabinet (Postgres) and the "find me something like this" librarian (ChromaDB).
- **Example to build:** a tiny FastAPI `/ask` endpoint that does a similarity search over a few documents with ChromaDB and returns the top matches, plus a SQL lookup for comparison.
- **Proves:** REST APIs, SQL, agentic AI, team Git/code review.

### 2. Vulnerability-to-ATT&CK Mapping Prototype (team, Summer 2025)
- **What it was:** an AI agent that tells analysts what an attacker could do with each scan finding (e.g., FTP default credentials → T1078.001). I owned technique extraction: parsed the ATT&CK Enterprise STIX 2.x dataset into JSON (679 techniques: 211 parent, 468 sub), exposed through an MCP server built on FastMCP, which the LLM called via OpenAI function calling; orchestrated with LangGraph.
- **Layers:** Backend/data = Python parsing + MCP tool server · Integration = the LLM calling tools like an API client.
- **ELI5 hook:** I turned a giant messy cookbook into clean recipe cards, then gave the chef a phone number (MCP) to call for any card.
- **Example to build:** parse a small STIX-style JSON sample into clean records, and a FastMCP server with one `lookup_technique(id)` tool.
- **Proves:** integrating with enterprise APIs and data services, owning a component.

### 3. AWS IAM Governance Lab (Aug 2026)
- **What it was:** a serverless Python app that audits every IAM user weekly with Boto3 and flags 4 risk types: admin policy attached directly to a user (critical), access keys older than 90 days (high), missing MFA (medium), inline policies (medium). Runs as Lambda on a weekly EventBridge schedule, writes JSON and text reports to a versioned S3 bucket with public access blocked, and the function's own role is least-privilege.
- **Layers:** Backend = Lambda + rules · Storage = S3 · Shipping = scheduled, serverless deploy.
- **ELI5 hook:** a weekly kitchen inspection robot that checks every employee's keys and writes a report into a locked filing box.
- **Example to build:** the audit rules as pure Python functions plus **pytest tests with moto** (fake AWS). This becomes the backend of the dashboard below.
- **Proves:** AWS, deployment concepts, least privilege, testing.

### 4. Automated Secret Scanning Pipeline (Jul–Aug 2026)
- **What it was:** Gitleaks in a GitHub Actions workflow that scans every push and PR and fails the build on a match, plus GitHub Push Protection as a second layer; tested with fake keys, then confirmed full history across all branches was clean.
- **Layers:** Shipping/CI.
- **ELI5 hook:** the robot health inspector who refuses to let any dish with a hidden key in it leave the kitchen.
- **Example to build:** the workflow YAML, plus the **same pipeline as `.gitlab-ci.yml`** (Franklin Templeton uses GitLab), with lint + test + scan stages.
- **Proves:** CI/CD, Git, enterprise security standards.

### 5. Drone-VLM Detection
- **What it was:** a DJI Tello flies a grid pattern and streams video to a local vision-language model (SmolVLM); every fifth frame is analyzed for risks (unlocked computers, USB drives, passwords on whiteboards), each logged by location; fully offline.
- **Layers:** Backend/processing pipeline · Data = event log.
- **ELI5 hook:** a security guard who walks the floor, takes a photo every few steps, and writes down anything risky and where it was.
- **Example to build:** an OpenCV loop over a video file that samples every Nth frame and logs a fake detection with a location to JSON (no drone or model needed).
- **Proves:** Python pipelines, working with models offline, privacy by design.

### 6. Microsoft Sentinel Lab + SOC Home Lab (Splunk)
- **What it was:** a Windows 11 VM with Sysmon feeding Microsoft Sentinel through the Azure Monitor Agent and two data collection rules; verified ingestion with KQL and traced test commands back to the exact user, host, time and command line. Splunk practice for log search and alert investigation.
- **Layers:** Monitoring/observability.
- **ELI5 hook:** rewinding the kitchen cameras to find exactly who did what, and when.
- **Example to build:** structured JSON logging in the FastAPI app plus a short "how I'd root-cause this bug from logs" walkthrough.
- **Proves:** monitoring, troubleshooting, root-cause analysis.

### Connect them all
After the breakdowns, draw one diagram showing how all six projects together cover the full stack (front end → API → backend → database → auth → CI → monitoring), and mark the gaps the dashboard closes (React, TypeScript, Okta, tests).

---

## TASK 2: Build the IAM Audit Dashboard (closes the gaps)
A full-stack app built on top of Project 3. One sentence for the interview: *"I built a security tool in Python, then put a production-style web app on top of it."*

**Stack:** React + TypeScript (Vite) · FastAPI · PostgreSQL · Okta (OIDC, authorization code flow + PKCE; FastAPI validates the Bearer access token) · pytest + moto, Vitest + React Testing Library · Docker Compose · GitHub Actions (lint, test, Gitleaks)

**Layout:**
```
iam-audit-dashboard/
├─ backend/
│  ├─ app/main.py        # FastAPI app + routes (GET /findings)
│  ├─ app/rules.py       # audit rules from the IAM lab
│  ├─ app/db.py          # Postgres access (parameterized queries / SQLAlchemy)
│  ├─ app/auth.py        # validate Okta access token (signature, exp, iss, aud)
│  └─ tests/             # pytest + moto
├─ frontend/
│  ├─ src/components/    # FindingsTable, SeverityBadge, SummaryCards, LoginButton
│  ├─ src/types.ts       # Finding type
│  └─ src/App.tsx
├─ examples/             # Task 1 teaching examples, one folder per project
├─ docker-compose.yml
└─ .github/workflows/ci.yml
```

**Plan: finish everything by Saturday 12/5** (Sunday is buffer/rest, interview Mon 12/7). Being able to explain my projects comes first, a working demo second, extra polish last. Move fast: short explanations, small examples.
| When | Goal |
|---|---|
| **Fri 12/4 afternoon** | Task 1 in full for the top 3 projects (Sensemaking, IAM Lab, Secret Scanning); a quick pass on the other 3 (Drone, ATT&CK, Sentinel), with an example only if quick. |
| **Fri 12/4 evening** | Scaffold the repo. **Backend first** (my strength): FastAPI `GET /findings` serving the IAM rules' output from **SQLite** (parameterized queries), plus pytest tests for the rules with moto. |
| **Sat 12/5 morning** | **Front end:** Vite react-ts → `Finding` type, `FindingsTable`, `SeverityBadge`, severity filter (useState/useEffect fetch), CORS fixed. Teach React as we build it. |
| **Sat 12/5 midday** | GitHub Actions CI (lint + pytest + Gitleaks), README with architecture diagram + screenshot, push and pin the repo. |
| **Sat 12/5 afternoon (stretch)** | Okta login with PKCE + FastAPI token check. Hard stop at a set time; if it's not done, I must be able to *explain* the flow cold. |
| **Sat 12/5 evening** | Rehearse the 2-min demo + 60-sec stories, then a mock interview (React, auth, testing, project deep dives). |
| **Sun 12/6** | Buffer only: fix anything broken, light review of the ★ journal cards. |
| **Mon 12/7** | Interview. |

**Cut for time:** Vitest tests, Docker Compose, Postgres (mention all three as next steps), and Okta if it runs past the hard stop.

**Status (updated Sat 12/5):**
- ✅ **Backend DONE and running on my Mac:** `backend/` has FastAPI (`/health`, `/findings?severity=`, `/summary`), SQLite with parameterized queries, `seed.py` demo data (6 users → 8 findings), and 13 passing pytest tests (rules, moto collector, API). I can explain separation of concerns, parameterized queries, and 422 validation.
- ⚠️ **My Mac runs Python 3.9** (Apple Command Line Tools). Keep code 3.9-compatible: `from __future__ import annotations` in modules, and `Optional[...]`/`List[...]` in FastAPI signatures. Start the backend with: `cd backend && source .venv/bin/activate && uvicorn app.main:app --reload`
- ⏭️ **NEXT: the React + TypeScript front end** (Saturday's main job). CORS already allows `http://localhost:5173`. Check whether Node.js is installed (`node -v`); if not, help me install the LTS version. Then: Vite react-ts → `Finding` type mirroring `FindingOut` → `SeverityBadge` → `FindingsTable` → summary cards from `/summary` → severity filter. Teach each React concept right before we use it.
- Then: git init, push to GitHub, GitHub Actions CI, README screenshot. Okta only if time allows.
- Task 1 (project breakdowns) is still open; fit it in after the front end, or Saturday evening during rehearsal.

## Rules
- Never commit secrets. Okta client ID and issuer go in `.env` (git-ignored); keep Gitleaks in CI.
- Explain before you code, keep examples small, and run them so I can see the output.
- Skip building Java/Spring; only map it (Controller ↔ router, Service ↔ logic, Repository ↔ DB queries).
