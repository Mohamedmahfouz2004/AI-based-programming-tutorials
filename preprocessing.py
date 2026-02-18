import os
import json
import pandas as pd
from PyPDF2 import PdfReader
from docx import Document
from pptx import Presentation
import ebooklib
from ebooklib import epub
from bs4 import BeautifulSoup
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings("ignore")

# Ensure output directory exists
os.makedirs("output", exist_ok=True)

def extract_text_from_pdf(file_path):
    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    except Exception as e:
        print(f"Error reading PDF {file_path}: {e}")
    return text

def extract_text_from_docx(file_path):
    text = ""
    try:
        doc = Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        print(f"Error reading DOCX {file_path}: {e}")
    return text

def extract_text_from_pptx(file_path):
    text = ""
    try:
        prs = Presentation(file_path)
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"
    except Exception as e:
        print(f"Error reading PPTX {file_path}: {e}")
    return text

def extract_text_from_epub(file_path):
    text = ""
    try:
        book = epub.read_epub(file_path)
        for item in book.get_items():
            if item.get_type() == ebooklib.ITEM_DOCUMENT:
                soup = BeautifulSoup(item.get_content(), 'html.parser')
                text += soup.get_text() + "\n"
    except Exception as e:
        print(f"Error reading EPUB {file_path}: {e}")
    return text

def extract_text_from_excel(file_path):
    text = ""
    try:
        df = pd.read_csv(file_path)
        text = df.to_string()
    except Exception as e:
        print(f"Error reading Excel/CSV {file_path}: {e}")
    return text

def clean_text(text):
    """
    Basic text cleaning:
    - Replaces multiple newlines/spaces with single space/newline.
    - Strips leading/trailing whitespace.
    """
    if not text:
        return ""
    # Replace multiple newlines with a single newline
    text = "\n".join([line.strip() for line in text.splitlines() if line.strip()])
    return text

files_to_process = [
    {"name": "Graduation_Project_Report_Final.pdf", "type": "pdf"},
    {"name": "Healthcare-Diabetes.csv", "type": "csv"},
    {"name": "Lecture_08_IoT_AWS_Core.docx", "type": "docx"},
    {"name": "final presentation.pptx", "type": "pptx"},
    {"name": "pg11-images.epub", "type": "epub"}
]

print("Starting preprocessing...")

for file_info in files_to_process:
    file_name = file_info["name"]
    file_type = file_info["type"]
    
    if os.path.exists(file_name):
        print(f"Processing {file_name}...")
        content = ""
        
        if file_type == "pdf":
            content = extract_text_from_pdf(file_name)
        elif file_type == "csv":
            content = extract_text_from_excel(file_name)
        elif file_type == "docx":
            content = extract_text_from_docx(file_name)
        elif file_type == "pptx":
            content = extract_text_from_pptx(file_name)
        elif file_type == "epub":
            content = extract_text_from_epub(file_name)
            
        # Apply preprocessing/cleaning
        content = clean_text(content)
        
        # Create JSON structure
        output_data = {
            "filename": file_name,
            "content": content,
            "metadata": {
                "file_type": file_type,
                "processed_status": "success" if content else "failed"
            }
        }
        
        # Save to output folder
        output_filename = os.path.join("output", f"{file_name}.json")
        with open(output_filename, "w", encoding="utf-8") as f:
            json.dump(output_data, f, ensure_ascii=False, indent=4)
            
        print(f"Saved processed data to {output_filename}")
    else:
        print(f"File {file_name} not found.")

print("Preprocessing complete.")
