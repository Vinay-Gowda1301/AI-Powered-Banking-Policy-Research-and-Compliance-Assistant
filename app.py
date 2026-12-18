import streamlit as st
from pathlib import Path
from src.config import RAW_DIR
from src.ingestion import ingest,ingest_folder
from src.graph import run
from src.database import init,save,all_cases,one
from src.reporting import pdf
st.set_page_config(page_title="Bank Policy Assistant",layout="wide")
init();st.title("Bank Policy & Customer Compliance Assistant");st.caption("Capstone-II | Multi-agent RBI policy research and compliance support")
with st.sidebar:
 st.header("Knowledge base");files=st.file_uploader("Upload official RBI PDFs",type=["pdf"],accept_multiple_files=True)
 if st.button("Index uploaded PDFs",disabled=not files):
  RAW_DIR.mkdir(parents=True,exist_ok=True);paths=[]
  for f in files:
   p=RAW_DIR/Path(f.name).name;p.write_bytes(f.getbuffer());paths.append(p)
  try:st.success(f"Indexed {ingest(paths)} chunks")
  except Exception as e:st.error(str(e))
 if st.button("Index data/raw folder"):
  try:st.success(f"Indexed {ingest_folder()} chunks")
  except Exception as e:st.error(str(e))
 st.divider();st.subheader("Recent cases")
 for c in all_cases()[:8]:st.caption(f"#{c['id']} · {c['question'][:55]}")
a,b,c=st.tabs(["Ask & analyse","Case history","Modules"])
with a:
 q=st.text_area("Policy question / compliance issue")
 org=st.text_area("Organisation or process context (optional; no personal data)")
 if st.button("Run multi-agent analysis",type="primary",disabled=not q.strip()):
  with st.spinner("Supervisor coordinating specialist agents..."):
   try:
    x=run(q.strip(),org.strip());analysis={k:x.get(k,"") for k in ["mapping","risks","verification","report","trace","evidence"]}
    st.session_state.case=one(save(q.strip(),x.get("answer",""),analysis))
   except Exception as e:st.error(f"{e}. Check API key and indexed RBI PDFs.")
 case=st.session_state.get("case")
 if case:
  st.subheader(f"Case #{case['id']}")
  st.markdown("#### Policy Research Agent");st.write(case["answer"])
  for title,key in [("Compliance Mapping Agent","mapping"),("Risk Assessment Agent","risks"),("Verification Agent","verification")]:
   st.markdown("#### "+title);st.write(case["analysis"].get(key,""))
  left,right=st.columns(2)
  with left:
   st.markdown("#### Agent execution trace")
   for x in case["analysis"].get("trace",[]):st.success(x)
  with right:
   st.markdown("#### Evidence")
   for i,e in enumerate(case["analysis"].get("evidence",[]),1):
    with st.expander(f"{i}. {e['source']} · page {e['page']}"):st.write(e["text"])
  st.warning("Review source passages and current RBI publications before approving report export.")
  if st.checkbox("I have reviewed the evidence and approve this report.",key=f"approve{case['id']}"):
   st.download_button("Download reviewed PDF report",pdf(case),file_name=f"bank_policy_case_{case['id']}.pdf",mime="application/pdf")
with b:
 for x in all_cases():
  with st.expander(f"#{x['id']} · {x['created_at'][:16]} · {x['question'][:80]}"):
   st.write(x["answer"] or "")
   if st.button(f"Load case {x['id']}",key=f"load{x['id']}"):st.session_state.case=one(x["id"])
with c:
 st.markdown("- **Supervisor:** coordinates the workflow.\n- **Policy Research Agent:** retrieves and explains RBI requirements.\n- **Compliance Mapping Agent:** maps evidence to described processes.\n- **Risk Assessment Agent:** creates preliminary likelihood-impact ratings.\n- **Verification Agent:** checks claims against retrieved passages.\n- **Report Agent:** drafts a structured report.\n- **Hybrid RAG:** semantic + keyword retrieval.\n- **Memory:** SQLite case history.\n- **Human review:** approval gate before PDF export.")
 st.info("The knowledge base starts empty. Upload current official RBI PDFs and index them before asking questions.")
