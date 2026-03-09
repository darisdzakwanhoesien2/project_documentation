import os
import re
from PyPDF2 import PdfReader

def pdf_to_text(pdf_path: str) -> str:
    """
    Extract text from a PDF file with improved formatting.

    Args:
        pdf_path (str): Path to the PDF file.

    Returns:
        str: Extracted and cleaned text from the PDF.
    """
    pages_text = []
    with open(pdf_path, "rb") as f:
        reader = PdfReader(f)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                pages_text.append(page_text)

    # Join pages with double newlines to separate pages
    full_text = "\n\n".join(pages_text)

    # Remove hyphenation at line breaks (e.g., "Retrieval-\nAugmented" -> "Retrieval-Augmented")
    full_text = re.sub(r"(\w+)-\n(\w+)", r"\1\2", full_text)

    # Replace line breaks within paragraphs with spaces
    full_text = re.sub(r"(?<!\n)\n(?!\n)", " ", full_text)

    # Normalize multiple newlines to double newlines
    full_text = re.sub(r"\n{3,}", "\n\n", full_text)

    # Normalize multiple spaces to single space
    full_text = re.sub(r" {2,}", " ", full_text)

    return full_text.strip()

def save_text_to_file(text: str, output_path: str):
    """
    Save extracted text to a text file.

    Args:
        text (str): Text to save.
        output_path (str): Path to the output text file.
    """
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    pdf_path = "./MedicalGraphRAG and transfer to ESG.pdf"
    output_txt_path = "./MedicalGraphRAG_and_transfer_to_ESG.txt"
    if os.path.exists(pdf_path):
        text = pdf_to_text(pdf_path)
        save_text_to_file(text, output_txt_path)
        print(f"Text extracted from {pdf_path} and saved to {output_txt_path}")
    else:
        print(f"PDF file not found at path: {pdf_path}")
