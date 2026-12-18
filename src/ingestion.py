import re,hashlib,json
from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from .config import *
def store():
 if not OPENAI_API_KEY:raise RuntimeError("Set OPENAI_API_KEY in .env")
 return Chroma(collection_name=COLLECTION_NAME,persist_directory=CHROMA_DIR,embedding_function=OpenAIEmbeddings(model=EMBEDDING_MODEL,api_key=OPENAI_API_KEY))
def ingest(paths):
 splitter=RecursiveCharacterTextSplitter(chunk_size=1100,chunk_overlap=180)
 docs=[]
 for path in paths:
  for page_no,page in enumerate(PdfReader(str(path)).pages,1):
   txt=re.sub(r"\\s+"," ",page.extract_text() or "").strip()
   if not txt:continue
   base=Document(page_content=txt,metadata={"source":Path(path).name,"page":page_no})
   for j,d in enumerate(splitter.split_documents([base])):
    d.metadata["chunk_id"]=hashlib.sha1(f"{path}|{page_no}|{j}|{d.page_content[:60]}".encode()).hexdigest();docs.append(d)
 if not docs:return 0
 vs=store();ids=[d.metadata["chunk_id"] for d in docs]
 try:vs.delete(ids=ids)
 except Exception:pass
 vs.add_documents(docs,ids=ids)
 PROCESSED_DIR.mkdir(parents=True,exist_ok=True)
 (PROCESSED_DIR/"manifest.json").write_text(json.dumps({"files":[Path(p).name for p in paths],"chunks":len(docs)},indent=2))
 return len(docs)
def ingest_folder():
 RAW_DIR.mkdir(parents=True,exist_ok=True);ps=list(RAW_DIR.glob("*.pdf"))
 if not ps:raise FileNotFoundError("Put RBI PDF files in data/raw first.")
 return ingest(ps)
