from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from .config import OPENAI_API_KEY,OPENAI_MODEL
def ask(prompt):
 if not OPENAI_API_KEY:raise RuntimeError("Set OPENAI_API_KEY in .env")
 return ChatOpenAI(model=OPENAI_MODEL,temperature=.1,api_key=OPENAI_API_KEY).invoke([HumanMessage(content=prompt)]).content
def context(ev):
 return "\\n\\n".join(f"[{i}] {e['source']} page {e['page']}\\n{e['text']}" for i,e in enumerate(ev,1)) or "No retrieved evidence."
def research(q,e):return ask(f"You are the RBI Policy Research Agent. Answer only from evidence. Never invent rules, rates or deadlines. State if insufficient and cite evidence numbers.\\nQ:{q}\\nEvidence:\\n{context(e)}")
def mapping(q,e,o):return ask(f"You are the Compliance Mapping Agent. Map supported RBI requirements to the described process. Do not certify compliance. Use labels Evidence identified / Potential gap / Not enough information.\\nQuestion:{q}\\nProcess:{o or 'Not supplied'}\\nEvidence:\\n{context(e)}")
def risk(q,m,e):return ask(f"You are Risk Assessment Agent. Return JSON array of preliminary risks with risk,rationale,likelihood 1-5,impact 1-5,score=likelihood*impact,severity,mitigation,evidence_refs. 1-4 Low,5-9 Moderate,10-15 High,16-25 Critical. Heuristic only, not validated.\\n{q}\\n{m}\\n{context(e)}")
def verify(q,a,e):return ask(f"You are independent Verification Agent. Check draft against excerpts, flag unsupported claims, then provide safer wording. Status Supported/Partially supported/Insufficient evidence.\\nQ:{q}\\nDraft:{a}\\nEvidence:\\n{context(e)}")
def report(q,a,m,r,v,e):return ask(f"Draft an academic case report with summary, policy findings, compliance mapping, preliminary risks, verification, limitations and sources. Not legal advice, audit or certification.\\n{q}\\n{a}\\n{m}\\n{r}\\n{v}\\n{context(e)}")
