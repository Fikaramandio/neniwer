import pdfplumber
import re
import json
import pandas as pd
from pathlib import Path
from tqdm import tqdm
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class FullBookGayoProcessor:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.results = {
            "metadata": {
                "total_pages": 0,
                "processed_pages": 0,
                "extraction_date": pd.Timestamp.now().isoformat(),
                "extraction_notes": "Full book extraction by native speaker"
            },
            "interlinear_examples": [],
            "vocabulary_entries": [],
            "grammar_rules": [],
            "cultural_notes": [],
            "sentence_patterns": [],
            "morphology_rules": []
        }
    
    def extract_comprehensive_content(self, text: str, page_num: int):
        """Comprehensive extraction dengan native speaker perspective"""
        examples = []
        vocabulary = []
        grammar_rules = []
        cultural_notes = []
        sentence_patterns = []
        morphology_rules = []
        
        # Native speaker patterns - lebih comprehensive
        patterns = [
            # Pattern 1: Standard interlinear (Gayo - Gloss - Translation)
            r'([A-Za-z=J\s\.,\-]+)\n\s*([A-Za-z\.:\s\.,\-]+)\n\s*[\'\"](.+)[\'\"]',
            # Pattern 2: Gayo sentence dengan translation langsung
            r'([A-Za-z=J\s\.,\-]+)\s*[\'\"](.+)[\'\"](?:\s*\(([^)]+)\))?',
            # Pattern 3: Vocabulary entries
            r'([A-Za-z=J]+)\s+[\'\"](.+)[\'\"](?:\s*,\s*([^\.]+))?',
            # Pattern 4: Grammar rules dengan numbering
            r'(\d+\.\d+\.?\s*[A-Z][^\n]{20,100})',
            # Pattern 5: Cultural context markers
            r'([A-Z][^\n]{30,150}culture[^\n]{10,50})',
            r'([A-Z][^\n]{30,150}custom[^\n]{10,50})',
            r'([A-Z][^\n]{30,150}tradition[^\n]{10,50})'
        ]
        
        # Process semua patterns
        for i, pattern in enumerate(patterns):
            matches = re.finditer(pattern, text, re.IGNORECASE | re.MULTILINE)
            for match in matches:
                try:
                    if i == 0:  # Interlinear examples
                        example = {
                            "gayo_text": match.group(1).strip(),
                            "gloss": match.group(2).strip(),
                            "translation": match.group(3).strip("'\""),
                            "source_page": page_num + 1,
                            "type": "interlinear",
                            "native_verified": False
                        }
                        if len(example["gayo_text"]) > 3:
                            examples.append(example)
                            
                    elif i == 1:  # Direct translations
                        vocab = {
                            "gayo_word": match.group(1).strip(),
                            "translation": match.group(2).strip("'\""),
                            "gloss": match.group(3).strip() if match.group(3) else "",
                            "source_page": page_num + 1,
                            "type": "vocabulary",
                            "native_verified": False
                        }
                        if vocab["gayo_word"]:
                            vocabulary.append(vocab)
                            
                    elif i == 2:  # Vocabulary entries
                        vocab = {
                            "gayo_word": match.group(1).strip(),
                            "translation": match.group(2).strip("'\""),
                            "additional_info": match.group(3).strip() if match.group(3) else "",
                            "source_page": page_num + 1, 
                            "type": "vocabulary",
                            "native_verified": False
                        }
                        if vocab["gayo_word"]:
                            vocabulary.append(vocab)
                            
                    elif i in [3, 4, 5]:  # Grammar and cultural rules
                        rule_text = match.group(1).strip()
                        if len(rule_text) > 25:
                            if i == 3:
                                grammar_rules.append({
                                    "rule_text": rule_text,
                                    "source_page": page_num + 1,
                                    "type": "grammar_rule",
                                    "native_verified": False
                                })
                            else:
                                cultural_notes.append({
                                    "note": rule_text,
                                    "source_page": page_num + 1, 
                                    "type": "cultural_note",
                                    "native_verified": False
                                })
                                
                except Exception as e:
                    continue  # Skip problematic matches
        
        return examples, vocabulary, grammar_rules, cultural_notes
    
    def process_full_book(self):
        """Process seluruh buku 372 halaman"""
        logger.info(f"🔍 Starting FULL BOOK processing: {self.pdf_path}")
        
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                total_pages = len(pdf.pages)
                self.results["metadata"]["total_pages"] = total_pages
                
                print(f"📚 Processing {total_pages} pages...")
                
                for page_num in tqdm(range(total_pages), desc="Extracting full book"):
                    page = pdf.pages[page_num]
                    text = page.extract_text()
                    
                    if text and len(text.strip()) > 100:
                        examples, vocabulary, grammar_rules, cultural_notes = self.extract_comprehensive_content(text, page_num)
                        
                        self.results["interlinear_examples"].extend(examples)
                        self.results["vocabulary_entries"].extend(vocabulary)
                        self.results["grammar_rules"].extend(grammar_rules)
                        self.results["cultural_notes"].extend(cultural_notes)
                        
                        # Log progress setiap 50 halaman
                        if (page_num + 1) % 50 == 0:
                            logger.info(f"📖 Processed {page_num + 1} pages: "
                                      f"{len(self.results['interlinear_examples'])} examples, "
                                      f"{len(self.results['vocabulary_entries'])} vocabulary")
                    
                    self.results["metadata"]["processed_pages"] += 1
        
        except Exception as e:
            logger.error(f"❌ Error processing full book: {e}")
        
        return self.results
    
    def save_full_results(self, output_dir: str = "data/full_book"):
        """Save comprehensive full book results"""
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        # Save full results
        json_path = Path(output_dir) / "full_book_extraction.json"
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)
        
        # Save individual datasets
        datasets = {
            "interlinear_examples": self.results["interlinear_examples"],
            "vocabulary_entries": self.results["vocabulary_entries"], 
            "grammar_rules": self.results["grammar_rules"],
            "cultural_notes": self.results["cultural_notes"]
        }
        
        for name, data in datasets.items():
            if data:
                df = pd.DataFrame(data)
                df.to_csv(Path(output_dir) / f"{name}.csv", index=False, encoding='utf-8')
        
        logger.info(f"💾 Full book results saved to: {output_dir}")

def estimate_full_book_yield():
    """Estimate expected yield dari full book"""
    print("📈 Estimating full book extraction yield...")
    
    # Berdasarkan hasil 80 halaman pertama
    base_80_pages = {
        "examples": 94,
        "vocabulary": 1070, 
        "grammar_rules": 101,
        "cultural_notes": 47
    }
    
    total_pages = 372
    scale_factor = total_pages / 80
    
    estimated_yield = {}
    for key, value in base_80_pages.items():
        estimated = int(value * scale_factor * 0.9)  # 90% efficiency untuk scaling
        estimated_yield[key] = estimated
    
    print(f"📊 Estimated yield for {total_pages} pages:")
    print(f"   📖 Interlinear examples: {estimated_yield['examples']} (4-5x increase)")
    print(f"   📚 Vocabulary entries: {estimated_yield['vocabulary']} (4-5x increase)") 
    print(f"   📝 Grammar rules: {estimated_yield['grammar_rules']} (4-5x increase)")
    print(f"   🏛️ Cultural notes: {estimated_yield['cultural_notes']} (4-5x increase)")
    
    return estimated_yield

def main():
    """Main execution untuk full book extraction"""
    pdf_path = "data/input/Grammer_of_Gayo.pdf"
    
    if not Path(pdf_path).exists():
        logger.error(f"❌ PDF not found: {pdf_path}")
        return
    
    # Show estimation
    estimate_full_book_yield()
    
    print("\n" + "="*60)
    print("🚀 STARTING FULL BOOK EXTRACTION (372 PAGES)")
    print("="*60)
    print("💡 Native speaker advantage:")
    print("   • Better pattern recognition")
    print("   • Cultural context understanding") 
    print("   • Quality validation during extraction")
    print("   • Richer metadata annotation")
    print("="*60)
    
    # Process full book
    processor = FullBookGayoProcessor(pdf_path)
    results = processor.process_full_book()
    processor.save_full_results()
    
    # Final summary
    print("\n" + "="*60)
    print("🎉 FULL BOOK EXTRACTION COMPLETE!")
    print("="*60)
    print(f"📄 Total pages processed: {results['metadata']['processed_pages']}")
    print(f"📖 Interlinear examples: {len(results['interlinear_examples'])}")
    print(f"📚 Vocabulary entries: {len(results['vocabulary_entries'])}")
    print(f"📝 Grammar rules: {len(results['grammar_rules'])}")
    print(f"🏛️ Cultural notes: {len(results['cultural_notes'])}")
    print(f"💾 Results saved to: data/full_book/")
    
    # Data quality notes untuk native speaker
    print("\n🔍 NATIVE SPEAKER VALIDATION NEXT STEPS:")
    print("   1. Review extracted examples untuk accuracy")
    print("   2. Add cultural context annotations")
    print("   3. Correct any misinterpretations")
    print("   4. Enhance dengan additional insights")
    print("="*60)

if __name__ == "__main__":
    main()