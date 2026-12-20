import streamlit as st
import fitz
import re


st.title("Document PDF Reader")
file=st.file_uploader("PDF Upload",type=["pdf"])

if file:
    doc = fitz.open(stream = file.read(), filetype="pdf")
    # text=""
    lines=[]
    pages=[]

    for pno, page in enumerate(doc):
        for x in page.get_text().split("\n"):
            if x.strip():
                lines.append(x.strip())
                pages.append(pno + 1)
    # text += page.get_text()
    # lines = [x.strip() for x in text.split("\n") if x.strip()]
    q=st.text_input("Ask your question")

    if q:
        Stop = ["what","is","why","when","where","who","which"]
        words = [word for word in re.findall(r'[a-z]+', q.lower()) if word not in Stop]
        best_i=-1
        best_score=0

        for i in range(len(lines)):
            score=sum(1 for word in words if word in lines[i].lower())
            if score > best_score:
                best_score=score
                best_i=i

        if best_i == -1:
            st.error("No answer found")
        else:
            ans = [lines[best_i]]
            for j in range(best_i +1, len(lines)):
                if re.match(r"^\d+\.",lines[j]) and "?" in lines[j]:
                    break
                ans.append(lines[j])
            st.info(f"Answer found on page {pages[best_i]}")
            st.success("\n\n".join(ans))
