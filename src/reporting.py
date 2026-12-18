from io import BytesIO
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
def pdf(case):
 b=BytesIO();doc=SimpleDocTemplate(b,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm);s=getSampleStyleSheet();x=case["analysis"]
 story=[Paragraph("Bank Policy & Customer Compliance Assistant",s["Title"]),Paragraph("Capstone-II Case Report",s["Heading2"]),Paragraph("Case "+str(case["id"]),s["BodyText"]),Paragraph(escape(case["question"]),s["BodyText"]),Spacer(1,10)]
 for title,val in [("Policy answer",case["answer"]),("Compliance mapping",x.get("mapping","")),("Risk assessment",x.get("risks","")),("Verification",x.get("verification","")),("Detailed report",x.get("report",""))]:
  story.append(Paragraph(title,s["Heading2"]))
  for line in str(val).splitlines():
   if line.strip():story.extend([Paragraph(escape(line),s["BodyText"]),Spacer(1,4)])
 story.append(Paragraph("Academic decision-support only. Not legal/financial advice, audit opinion or compliance certification. Verify current official RBI publications.",s["BodyText"]))
 doc.build(story);return b.getvalue()
