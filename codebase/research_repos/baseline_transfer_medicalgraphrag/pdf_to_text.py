import os
from typing import List
from PyPDF2 import PdfReader

def pdf_to_text(pdf_path: str) -> str:
    """
    Extract text from a PDF file.

    Args:
        pdf_path (str): Path to the PDF file.

    Returns:
        str: Extracted text from the PDF.
    """
    text = []
    with open(pdf_path, "rb") as f:
        reader = PdfReader(f)
        for page in reader.pages:
            text.append(page.extract_text())
    return "\n".join(text)

def load_pdfs_from_directory(directory: str) -> List[str]:
    """
    Load and extract text from all PDF files in a directory.

    Args:
        directory (str): Path to the directory containing PDF files.

    Returns:
        List[str]: List of extracted texts from each PDF file.
    """
    pdf_texts = []
    for filename in os.listdir(directory):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(directory, filename)
            text = pdf_to_text(pdf_path)
            pdf_texts.append(text)
    return pdf_texts

if __name__ == "__main__":
    # Example usage
    directory = "./Medical-Graph-RAG-main/dataset_esg_dummy"
    pdf_texts = load_pdfs_from_directory(directory)
    for i, text in enumerate(pdf_texts):
        print(f"--- Text from PDF {i+1} ---")
        print(text[:1000])  # Print first 1000 characters
        print()
