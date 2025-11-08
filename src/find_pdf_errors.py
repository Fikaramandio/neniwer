# src/find_pdf_errors_fixed.py
import pandas as pd
import json
from typing import Dict, List, Any

class PDFErrorDetector:
    def __init__(self):
        self.common_english_words = {
            'the', 'and', 'of', 'to', 'in', 'a', 'is', 'that', 'for', 'it',
            'with', 'as', 'was', 'on', 'are', 'this', 'by', 'be', 'from',
            'or', 'which', 'you', 'have', 'not', 'were', 'they', 'their',
            'has', 'would', 'what', 'will', 'there', 'been', 'who', 'may',
            'these', 'so', 'her', 'him', 'them', 'its', 'then', 'than',
            'aceh', 'gayo', 'term', 'language', 'study', 'studies', 'word',
            'words', 'form', 'forms', 'meaning', 'meanings', 'example',
            'examples', 'section', 'chapter', 'page', 'pages', 'book'
        }
    
    def detect_english_contamination(self, df: pd.DataFrame) -> Dict:
        """Deteksi kata English yang salah ter-extract sebagai vocabulary Gayo"""
        english_errors = []
        
        for idx, row in df.iterrows():
            word = str(row.get('gayo_word', '')).strip().lower()
            estimated_pos = str(row.get('estimated_pos', '')).lower()
            
            # Skip jika kosong atau terlalu panjang (kemungkinan kalimat)
            if not word or len(word) > 50:
                continue
                
            # Clean the word - remove extra whitespace and newlines
            word = word.replace('\n', ' ').strip()
            
            # Deteksi English words
            if (word in self.common_english_words or 
                self.looks_like_english_sentence(word)):
                
                english_errors.append({
                    'index': idx,
                    'gayo_word': word,
                    'estimated_pos': estimated_pos,
                    'translation': row.get('translation', ''),
                    'reason': 'English contamination'
                })
        
        return english_errors
    
    def looks_like_english_sentence(self, text: str) -> bool:
        """Check if text looks like an English sentence/phrase"""
        if len(text.split()) > 2:  # Multiple words - likely sentence
            return True
        
        # Common English patterns
        english_indicators = ['living in', 'separated from', 'studies have', 'as well as']
        for indicator in english_indicators:
            if indicator in text.lower():
                return True
                
        return False

def main():
    print("🚀 PDF EXTRACTION ERROR DETECTION - FINAL FIX")
    print("=" * 50)
    
    # Load data
    try:
        df = pd.read_csv('data/output/enhanced_vocabulary.csv')
        print(f"📊 Loaded vocabulary: {len(df)} entries")
        print(f"📋 Columns available: {list(df.columns)}")
    except FileNotFoundError:
        print("❌ File tidak ditemukan")
        return
    
    detector = PDFErrorDetector()
    
    # Deteksi errors
    print("🔍 Detecting English contamination...")
    english_errors = detector.detect_english_contamination(df)
    
    print(f"❌ ENGLISH CONTAMINATION DETECTED: {len(english_errors)}")
    
    # Show samples
    print("\n📋 SAMPLE ERRORS (first 10):")
    for i, error in enumerate(english_errors[:10]):
        print(f"  {i+1}. Index {error['index']}: '{error['gayo_word']}'")
        print(f"     Translation: {error['translation'][:50]}...")
    
    # Save error report
    error_report = {
        'total_entries': len(df),
        'english_contamination': len(english_errors),
        'contamination_rate': f"{(len(english_errors)/len(df))*100:.1f}%",
        'error_samples': english_errors[:20]
    }
    
    with open('data/output/pdf_error_report_fixed.json', 'w', encoding='utf-8') as f:
        json.dump(error_report, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Error report saved: data/output/pdf_error_report_fixed.json")
    print(f"📈 Contamination rate: {error_report['contamination_rate']}")

if __name__ == "__main__":
    main()