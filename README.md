# 📄 AI-Powered Resume Analyzer & CSV Generator

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=LangChain&logoColor=white)](https://www.langchain.com/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=Google%20Gemini&logoColor=white)](https://ai.google.dev/)

A powerful tool designed to streamline the recruitment process by bulk-analyzing resumes using Large Language Models (LLMs). This application allows users to upload a ZIP file of resumes (PDF/DOCX), extracts key information using Google's Gemini model, and exports the data into a structured CSV format.

🔗 **Repository:** [https://github.com/PG-Sreekanth/langchain-resume-analyzer](https://github.com/PG-Sreekanth/langchain-resume-analyzer)

## 🎯 Use Case & Problem Solved

### The Problem
Recruiters and HR professionals often face the daunting task of manually reviewing hundreds of resumes. Consolidating candidate data (Name, Email, Skills, Experience) into a spreadsheet for screening is tedious, time-consuming, and prone to human error.

### The Solution
This project automates the data extraction pipeline:
1.  **Bulk Processing:** Upload hundreds of resumes at once via a ZIP file.
2.  **Intelligent Extraction:** Uses **Gemini-2.5-flash-lite** via **LangChain** to intelligently parse unstructured text into a standardized JSON format.
3.  **Standardized Output:** key details like **Skills, Education, Experience Summary, and Contact Info** are organized into a clean Pandas DataFrame.
4.  **Instant Export:** Download the analyze data as a CSV for immediate use in ATS systems or Excel.

## ✨ Key Features

*   **Multi-Format Support:** Handles both `.pdf` and `.docx` resume formats.
*   **Smart Filtering:** Automatically detects and skips scanned or design-heavy resumes that lack extractable text.
*   **Structured Data:** Extracts specific fields: name, email, phone, skills, experience_summary, education, linkedin, github.
*   **Privacy-Focused:** Processes files locally in temporary directories during the session.

## 🛠️ Tech Stack

*   **Frontend:** [Streamlit](https://streamlit.io/) for a clean, responsive UI.
*   **LLM Orchestration:** [LangChain](https://www.langchain.com/) for prompt management and model interaction.
*   **Model:** Google Generative AI (`gemini-2.5-flash-lite`).
*   **Data Handling:** Pandas for data manipulation and CSV generation.
*   **File Parsing:** `pypdf` for PDFs and `python-docx` for Word documents.

## 🚀 Getting Started

### Prerequisites
*   Python 3.10+
*   A Google Cloud API Key with access to Gemini.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/PG-Sreekanth/langchain-resume-analyzer.git
    cd langchain-resume-analyzer
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r req.txt
    ```

3.  **Set up Environment Variables:**
    Create a `.env` file in the root directory and add your API key:
    ```env
    GOOGLE_API_KEY=your_google_api_key_here
    ```

4.  **Run the App:**
    ```bash
    streamlit run app.py
    ```

---
*Created by [PG-Sreekanth](https://github.com/PG-Sreekanth)*
