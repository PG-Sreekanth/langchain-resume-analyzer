import streamlit as st
import zipfile, tempfile, os, json
import pandas as pd

from dotenv import load_dotenv
from pypdf import PdfReader
from docx import Document

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

st.set_page_config("AI Resume Analyzer", "📄")
st.title("📄 AI Resume Analyzer → CSV")

# Prompt Template
PROMPT = PromptTemplate(
    template="""
Extract resume information and return ONLY valid JSON.
No markdown. No explanation.

JSON format:
{{
  "name": "",
  "email": "",
  "phone": "",
  "skills": [],
  "experience_summary": "",
  "education": "",
  "linkedin": "",
  "github": ""
}}

Resume text:
{resume_text}
""",
    input_variables=["resume_text"],
)

# Initialize LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0
)

# Helper functions
def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages[:3]:
        t = page.extract_text()
        if t:
            text += t
    return text.strip()

def read_docx(path):
    doc = Document(path)
    text = ""
    for p in doc.paragraphs:
        text += p.text + " "
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text += cell.text + " "
    return text.strip()

def clean_json(text):
    text = text.strip()
    if "```" in text:
        text = text.split("```")[1]
    start = text.find("{")
    end = text.rfind("}") + 1
    return text[start:end]

# Main UI
zip_file = st.file_uploader("Upload ZIP of resumes", type="zip")

if zip_file and st.button("Analyze"):
    results = []
    skipped = 0

    with tempfile.TemporaryDirectory() as tmp:
        zip_path = os.path.join(tmp, "resumes.zip")
        open(zip_path, "wb").write(zip_file.getbuffer())

        with zipfile.ZipFile(zip_path) as z:
            z.extractall(tmp)

        for root, _, files in os.walk(tmp):
            for f in files:
                if not f.lower().endswith((".pdf", ".docx")):
                    continue

                st.write("Processing:", f)
                path = os.path.join(root, f)

                text = read_pdf(path) if f.endswith(".pdf") else read_docx(path)

                # Skip files with insufficient content
                if len(text) < 300:
                    st.warning(f"Skipped (scanned/design resume): {f}")
                    skipped += 1
                    continue

                try:
                    response = llm.invoke(
                        PROMPT.format(resume_text=text[:3000])
                    )
                    cleaned = clean_json(response.content)
                    results.append(json.loads(cleaned))
                except Exception as e:
                    st.warning(f"Failed: {f}")

    if results:
        df = pd.DataFrame(results)
        st.success(f"Parsed {len(df)} resumes | Skipped {skipped}")
        st.dataframe(df)

        st.download_button(
            "Download CSV",
            df.to_csv(index=False),
            "resume_analysis.csv",
            "text/csv"
        )
    else:
        st.error("No resumes parsed")
