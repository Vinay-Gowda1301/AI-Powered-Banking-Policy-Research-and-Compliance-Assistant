# Bank Policy & Customer Compliance Assistant — Capstone II

Multi-agent RBI policy research and compliance-support prototype.

## Included Capstone-II features
LangGraph supervisor; specialist Policy Research, Compliance Mapping, Risk Assessment, Verification and Report agents; ChromaDB semantic + BM25 keyword hybrid retrieval; PDF upload/ingestion; source/page references; compliance gap analysis; heuristic likelihood-impact risk register; human review gate; SQLite case history; Streamlit dashboard; PDF report export.

## Setup
Python 3.11/3.12 recommended.
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Add your OpenAI API key to `.env`. Copy current, authorised RBI PDFs into `data/raw/`, then run:
```bash
python scripts/ingest.py
streamlit run app.py
```
You can also upload PDFs from the app sidebar.

Windows PowerShell:
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Suggested documents: current official RBI Credit/Debit Card Directions, KYC Master Direction and Integrated Ombudsman Scheme. Verify publication dates and amendments.

## Responsible use
Academic decision-support only—not legal/financial advice, regulatory interpretation, audit opinion or compliance certification. It does not access bank core systems or customer accounts. Do not upload customer PII, account/card details, passwords or confidential records. Risk scores are preliminary heuristics. Production use requires authentication, RBAC, encryption, audit logging, secure secrets and expert validation.
