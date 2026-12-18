import os
from pathlib import Path
from dotenv import load_dotenv
ROOT=Path(__file__).resolve().parents[1]
load_dotenv(ROOT/".env")
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY","")
OPENAI_MODEL=os.getenv("OPENAI_MODEL","gpt-4o-mini")
EMBEDDING_MODEL=os.getenv("OPENAI_EMBEDDING_MODEL","text-embedding-3-small")
CHROMA_DIR=str((ROOT/os.getenv("CHROMA_DIR","data/chroma")).resolve())
COLLECTION_NAME=os.getenv("COLLECTION_NAME","rbi_policy_capstone2")
SQLITE_PATH=str((ROOT/os.getenv("SQLITE_PATH","data/cases.sqlite3")).resolve())
TOP_K=int(os.getenv("TOP_K","8"))
RAW_DIR=ROOT/"data"/"raw"
PROCESSED_DIR=ROOT/"data"/"processed"
