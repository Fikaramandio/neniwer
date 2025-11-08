import pdfplumber
import pandas as pd
from pathlib import Path

def diagnose_pdf(pdf_path):
    """Diagnose PDF structure and extraction issues"""
    print(f"🔍 Diagnosing PDF: {pdf_path}")
    
    if not Path(pdf_path).exists():
        print("❌ PDF file not found!")
        return
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            print(f"📄 Total pages: {len(pdf.pages)}")
            
            # Test first 5 pages
            for page_num in range(min(5, len(pdf.pages))):
                page = pdf.pages[page_num]
                print(f"\n--- Page {page_num + 1} ---")
                
                # Try different extraction methods
                text = page.extract_text()
                print(f"Text extraction: {len(text) if text else 0} characters")
                
                if text:
                    print(f"First 200 chars: {text[:200]}")
                else:
                    print("❌ No text extracted - likely scanned PDF")
                    
                    # Check if it's image-based
                    images = page.images
                    print(f"Images found: {len(images)}")
                    
                    # Check tables
                    tables = page.find_tables()
                    print(f"Tables found: {len(tables)}")
                
    except Exception as e:
        print(f"❌ Error: {e}")

def extract_raw_structure(pdf_path, output_dir="data/debug"):
    """Extract raw PDF structure for analysis"""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num in range(min(10, len(pdf.pages))):
            page = pdf.pages[page_num]
            
            # Save raw text
            text = page.extract_text() or "NO_TEXT_EXTRACTED"
            with open(f"{output_dir}/page_{page_num+1}_raw.txt", "w", encoding="utf-8") as f:
                f.write(text)
            
            print(f"💾 Page {page_num+1} saved: {len(text)} chars")

if __name__ == "__main__":
    pdf_path = "data/input/Grammer_of_Gayo.pdf"
    diagnose_pdf(pdf_path)
    
    print("\n" + "="*50)
    print("Extracting raw structure...")
    extract_raw_structure(pdf_path)