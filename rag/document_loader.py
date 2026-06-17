import pdfplumber
from docx import Document
import pandas as pd
import os

def load_document(file_path: str) -> str:
    extension = os.path.splitext(file_path)[1].lower()
    
    if extension == ".pdf":
        return load_pdf(file_path)
    elif extension == ".docx":
        return load_docx(file_path)
    elif extension == ".txt":
        return load_txt(file_path)
    elif extension == ".xlsx" or extension == ".xls":
        return load_excel(file_path)
    else:
        raise ValueError(f"Unsupported file type: {extension}")

def load_pdf(file_path: str) -> str:
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"PDF reading error: {e}")
    return text

def load_docx(file_path: str) -> str:
    doc = Document(file_path)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text

def load_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def load_excel(file_path: str) -> str:
    text = ""
    try:
        excel_file = pd.ExcelFile(file_path)
        for sheet_name in excel_file.sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            text += f"Sheet: {sheet_name}\n"
            text += df.to_string() + "\n\n"
    except Exception as e:
        print(f"Excel reading error: {e}")
    return text