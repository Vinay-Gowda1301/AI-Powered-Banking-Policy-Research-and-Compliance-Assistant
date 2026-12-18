import re
from rank_bm25 import BM25Okapi
from langchain_core.documents import Document
from .ingestion import store
from .config import TOP_K
def tokens(s):return re.findall(r"[a-z0-9]+",s.lower())
def retrieve(q,k=TOP_K):
 vs=store()
 try:sem=vs.similarity_search_with_relevance_scores(q,k=k*2)
 except Exception:sem=[(d,.3) for d in vs.similarity_search(q,k=k*2)]
 raw=vs.get(include=["documents","metadatas"]);texts=raw.get("documents") or [];metas=raw.get("metadatas") or []
 ranks={};obj={}
 for rank,(d,score) in enumerate(sem,1):
  key=d.metadata.get("chunk_id") or (d.metadata.get("source"),d.metadata.get("page"),d.page_content[:40])
  ranks[key]=ranks.get(key,0)+1/(60+rank);obj[key]=(d,float(score))
 if texts:
  bm=BM25Okapi([tokens(t or "") for t in texts]);scores=bm.get_scores(tokens(q))
  for rank,i in enumerate(sorted(range(len(scores)),key=lambda n:scores[n],reverse=True)[:k*2],1):
   m=metas[i] or {};d=Document(page_content=texts[i],metadata=m);key=m.get("chunk_id",i)
   ranks[key]=ranks.get(key,0)+1/(60+rank);obj.setdefault(key,(d,.2))
 out=[]
 for key in sorted(ranks,key=ranks.get,reverse=True)[:k]:
  d,sc=obj[key];out.append({"text":d.page_content,"source":d.metadata.get("source","Unknown"),"page":d.metadata.get("page","?"),"score":round(ranks[key],5),"semantic_score":round(sc,3)})
 return out
