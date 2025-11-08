import pdfplumber
import re
import json
import pandas as pd
from pathlib import Path
from tqdm import tqdm
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class MixedGayoPDFProcessor:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.results = {
            "metadata": {
                "total_pages": 0,
                "text_pages": 0,
                "scanned_pages": 0,
                "extraction_date": pd.Timestamp.now().isoformat()
            },
            "interlinear_examples": [],
            "grammar_rules": [],
            "vocabulary_entries": [],
            "cultural_notes": []
        }
    
    def extract_from_text_page(self, text: str, page_num: int):
        """Extract content from pages with extractable text"""
        examples = []
        vocabulary = []
        
        # Pattern untuk interlinear examples
        interlinear_patterns = [
            # Standard 3-line pattern: Gayo - Gloss - Translation
            r'([A-Za-z=J\s\.,\-]+)\n\s*([A-Za-z\.:\s\.,\-]+)\n\s*[\'\"](.+)[\'\"]',
            # Variant dengan different spacing
            r'([A-Za-z=J\s\.,\-]+)\s*\n\s*([A-Za-z\.:\s\.,\-]+)\s*\n\s*[\'\"](.+)[\'\"]',
        ]
        
        for pattern in interlinear_patterns:
            matches = re.finditer(pattern, text, re.MULTILINE | re.DOTALL)
            for match in matches:
                if match.group(1) and match.group(3):  # Gayo text dan translation
                    example = {
                        "gayo_text": match.group(1).strip(),
                        "gloss": match.group(2).strip() if match.group(2) else "",
                        "translation": match.group(3).strip("'\""),
                        "source_page": page_num + 1,
                        "type": "interlinear",
                        "confidence": "high"
                    }
                    examples.append(example)
                    logger.info(f"🎯 Found interlinear: {example['gayo_text'][:40]}...")
        
        # Pattern untuk vocabulary entries
        vocab_patterns = [
            r'([A-Za-z=J\s\.,\-]+)\s+[\'\"](.+)[\'\"],?\s*([A-Za-z\s\.\-]+)?',  # Word: "translation" gloss
            r'([A-Za-z=J]+)\s*[\'\"](.+)[\'\"](?:\s*\(([^)]+)\))?',  # Word "translation" (gloss)
        ]
        
        for pattern in vocab_patterns:
            matches = re.finditer(pattern, text)
            for match in matches:
                if match.group(1) and match.group(2):
                    vocab = {
                        "gayo_word": match.group(1).strip(),
                        "translation": match.group(2).strip("'\""),
                        "gloss": match.group(3).strip() if match.group(3) else "",
                        "source_page": page_num + 1,
                        "type": "vocabulary"
                    }
                    vocabulary.append(vocab)
        
        return examples, vocabulary
    
    def extract_grammar_rules(self, text: str, page_num: int):
        """Extract grammar rules and linguistic patterns"""
        rules = []
        
        # Look for section headers (likely contain grammar rules)
        section_patterns = [
            r'\b(\d+\.\d+\s+[A-Z][^\n]{10,50})',  # 1.1 Section Title
            r'\b([A-Z][^\n]{10,80}rule[s]?[^\n]*)',  # ... rule ...
            r'\b([A-Z][^\n]{10,80}pattern[s]?[^\n]*)',  # ... pattern ...
            r'\b([A-Z][^\n]{10,80}structure[^\n]*)',  # ... structure ...
        ]
        
        for pattern in section_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                rule_text = match.group(1).strip()
                if len(rule_text) > 15:
                    rules.append({
                        "rule_text": rule_text,
                        "source_page": page_num + 1,
                        "type": "grammar_rule"
                    })
        
        return rules
    
    def extract_cultural_notes(self, text: str, page_num: int):
        """Extract cultural and contextual notes"""
        notes = []
        
        cultural_indicators = [
            'culture', 'cultural', 'tradition', 'traditional', 
            'custom', 'society', 'social', 'community', 'Gayo people'
        ]
        
        sentences = re.split(r'[.!?]', text)
        for sentence in sentences:
            if any(indicator in sentence.lower() for indicator in cultural_indicators):
                if len(sentence.strip()) > 20:
                    notes.append({
                        "note": sentence.strip(),
                        "source_page": page_num + 1,
                        "type": "cultural_note"
                    })
        
        return notes
    
    def process_mixed_pdf(self, max_pages: int = 80):
        """Process PDF dengan mixed text/scanned content"""
        logger.info(f"🔍 Processing mixed PDF: {self.pdf_path}")
        
        with pdfplumber.open(self.pdf_path) as pdf:
            total_pages = min(len(pdf.pages), max_pages)
            self.results["metadata"]["total_pages"] = total_pages
            
            for page_num in tqdm(range(total_pages), desc="Processing pages"):
                page = pdf.pages[page_num]
                text = page.extract_text()
                
                if text and len(text.strip()) > 200:  # Reasonable text content
                    self.results["metadata"]["text_pages"] += 1
                    
                    # Extract from text pages
                    examples, vocabulary = self.extract_from_text_page(text, page_num)
                    rules = self.extract_grammar_rules(text, page_num)
                    cultural_notes = self.extract_cultural_notes(text, page_num)
                    
                    self.results["interlinear_examples"].extend(examples)
                    self.results["vocabulary_entries"].extend(vocabulary)
                    self.results["grammar_rules"].extend(rules)
                    self.results["cultural_notes"].extend(cultural_notes)
                    
                    logger.info(f"📄 Page {page_num+1}: Found {len(examples)} examples, {len(vocabulary)} vocab")
                    
                else:
                    self.results["metadata"]["scanned_pages"] += 1
                    logger.warning(f"🖼️ Page {page_num+1}: Scanned/image-based (no text)")
        
        return self.results
    
    def save_detailed_results(self, output_dir: str = "data/output"):
        """Save comprehensive results"""
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        # Save full results
        with open(Path(output_dir) / "mixed_pdf_extraction.json", 'w', encoding='utf-8') as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)
        
        # Save individual datasets as CSV
        if self.results["interlinear_examples"]:
            pd.DataFrame(self.results["interlinear_examples"]).to_csv(
                Path(output_dir) / "interlinear_examples.csv", index=False, encoding='utf-8')
        
        if self.results["vocabulary_entries"]:
            pd.DataFrame(self.results["vocabulary_entries"]).to_csv(
                Path(output_dir) / "vocabulary_entries.csv", index=False, encoding='utf-8')
        
        if self.results["grammar_rules"]:
            pd.DataFrame(self.results["grammar_rules"]).to_csv(
                Path(output_dir) / "grammar_rules.csv", index=False, encoding='utf-8')
        
        logger.info(f"💾 Detailed results saved to: {output_dir}")

def analyze_pdf_structure(pdf_path, sample_pages=10):
    """Analyze PDF structure untuk optimal processing"""
    print("🔍 Analyzing PDF structure...")
    
    with pdfplumber.open(pdf_path) as pdf:
        text_stats = []
        
        for page_num in range(min(sample_pages, len(pdf.pages))):
            page = pdf.pages[page_num]
            text = page.extract_text() or ""
            
            text_stats.append({
                "page": page_num + 1,
                "has_text": len(text.strip()) > 100,
                "text_length": len(text),
                "first_lines": text.split('\n')[:3] if text else []
            })
        
        # Analysis summary
        text_pages = sum(1 for stat in text_stats if stat["has_text"])
        scanned_pages = len(text_stats) - text_pages
        
        print(f"📊 Structure Analysis (first {sample_pages} pages):")
        print(f"   Text-based pages: {text_pages}")
        print(f"   Scanned pages: {scanned_pages}")
        print(f"   Text ratio: {text_pages/len(text_stats)*100:.1f}%")
        
        # Show samples from text pages
        print("\n📝 Sample content from text pages:")
        for stat in text_stats[:3]:  # First 3 pages
            if stat["has_text"]:
                print(f"   Page {stat['page']}: {stat['first_lines'][0][:80]}...")

def main():
    """Main execution with structure analysis"""
    pdf_path = "data/input/Grammer_of_Gayo.pdf"
    
    if not Path(pdf_path).exists():
        logger.error(f"❌ PDF not found: {pdf_path}")
        return
    
    # First analyze the PDF structure
    analyze_pdf_structure(pdf_path)
    
    print("\n" + "="*50)
    print("Starting detailed extraction...")
    print("="*50)
    
    # Process the PDF
    processor = MixedGayoPDFProcessor(pdf_path)
    results = processor.process_mixed_pdf(max_pages=80)  # Process all pages
    processor.save_detailed_results()
    
    # Comprehensive summary
    print("\n" + "="*60)
    print("📊 MIXED PDF EXTRACTION SUMMARY")
    print("="*60)
    print(f"📄 Total pages: {results['metadata']['total_pages']}")
    print(f"📖 Text pages: {results['metadata']['text_pages']}")
    print(f"🖼️ Scanned pages: {results['metadata']['scanned_pages']}")
    print(f"🎯 Interlinear examples: {len(results['interlinear_examples'])}")
    print(f"📚 Vocabulary entries: {len(results['vocabulary_entries'])}")
    print(f"📝 Grammar rules: {len(results['grammar_rules'])}")
    print(f"🏛️ Cultural notes: {len(results['cultural_notes'])}")
    print(f"💾 Results saved to: data/output/")
    
    # Recommendations based on results
    if results['metadata']['scanned_pages'] > results['metadata']['text_pages'] * 2:
        print("\n⚠️  RECOMMENDATION: Consider OCR for scanned pages")
        print("   Many pages are image-based and need OCR conversion")
    print("="*60)

if __name__ == "__main__":
    main()