# src/systematic_correction.py - FIXED VERSION
import pandas as pd
import json
import re

class SystematicCorrector:
    def __init__(self):
        # Common Gayo words yang sudah terverifikasi
        self.verified_gayo_words = {
            'ni', 'ku', 'si', 'pe', 'ke', 'aku', 'kamu', 'kami', 'kite', 'kami',
            'ari', 'wari', 'bulan', 'tahun', 'rumah', 'kampong', 'laut', 'gunung',
            'makan', 'minum', 'jalan', 'dengar', 'lihat', 'buat', 'kerja',
            'kene', 'kono', 'sini', 'situ', 'sana', 'ini', 'itu', 'sape', 'ape'
        }
        
        # English linguistic terms yang sering muncul di PDF
        self.linguistic_terms = {
            'the', 'and', 'of', 'to', 'in', 'a', 'is', 'that', 'for', 'it',
            'with', 'as', 'was', 'on', 'are', 'this', 'by', 'be', 'from',
            'or', 'which', 'you', 'have', 'not', 'were', 'they', 'their',
            'has', 'would', 'what', 'will', 'there', 'been', 'who', 'may',
            'these', 'so', 'her', 'him', 'them', 'its', 'then', 'than',
            'noun', 'verb', 'adjective', 'pronoun', 'particle', 'prefix',
            'suffix', 'root', 'stem', 'clitic', 'affix', 'morpheme'
        }
        
        # Common English words untuk deteksi
        self.common_english_words = {
            'the', 'and', 'of', 'to', 'in', 'a', 'is', 'that', 'for', 'it',
            'with', 'as', 'was', 'on', 'are', 'this', 'by', 'be', 'from'
        }
    
    def is_likely_gayo_word(self, word: str) -> bool:
        """Check if word is likely a genuine Gayo word"""
        if not word or pd.isna(word):
            return False
            
        word = str(word).strip().lower()
        
        # Skip jika terlalu panjang (kemungkinan kalimat)
        if len(word) > 30:
            return False
            
        # Skip jika mengandung multiple words
        if len(word.split()) > 1:
            return False
            
        # Skip English words
        if word in self.linguistic_terms:
            return False
            
        # Skip common English words
        if word in self.common_english_words:
            return False
            
        # Verified Gayo words
        if word in self.verified_gayo_words:
            return True
            
        # Basic checks untuk valid word
        if (2 <= len(word) <= 20 and 
            re.match(r'^[a-zA-Z]+$', word) and
            any(char in 'aeiou' for char in word.lower())):
            return True
            
        return False
    
    def identify_clean_entries(self, df: pd.DataFrame) -> pd.DataFrame:
        """Identifikasi entries yang kemungkinan besar benar Gayo words"""
        clean_entries = []
        
        for idx, row in df.iterrows():
            word = str(row['gayo_word']).strip()
            
            if self.is_likely_gayo_word(word):
                clean_entries.append(row)
        
        return pd.DataFrame(clean_entries)
    
    def identify_problematic_entries(self, df: pd.DataFrame) -> pd.DataFrame:
        """Identifikasi entries yang perlu koreksi"""
        problematic_entries = []
        
        for idx, row in df.iterrows():
            word = str(row['gayo_word']).strip()
            
            if not self.is_likely_gayo_word(word):
                problematic_entries.append(row)
        
        return pd.DataFrame(problematic_entries)

def main():
    print("🔧 SYSTEMATIC CORRECTION PIPELINE - FINAL")
    print("=" * 50)
    
    # Load data
    df = pd.read_csv('data/output/enhanced_vocabulary.csv')
    print(f"📊 Total entries: {len(df)}")
    
    corrector = SystematicCorrector()
    
    # Pisahkan data clean vs problematic
    clean_entries = corrector.identify_clean_entries(df)
    problematic_entries = corrector.identify_problematic_entries(df)
    
    print(f"✅ CLEAN ENTRIES: {len(clean_entries)}")
    print(f"❌ PROBLEMATIC ENTRIES: {len(problematic_entries)}")
    
    # Save results - OVERWRITE existing files
    if len(clean_entries) > 0:
        clean_entries.to_csv('data/output/cleaned_vocabulary.csv', index=False)
        print(f"💾 Saved clean entries: {len(clean_entries)}")
    
    if len(problematic_entries) > 0:
        problematic_entries.to_csv('data/output/needs_correction.csv', index=False)
        print(f"💾 Saved problematic entries: {len(problematic_entries)}")
    
    # Analysis report - OVERWRITE existing file
    analysis = {
        'total_original_entries': len(df),
        'clean_entries_count': len(clean_entries),
        'problematic_entries_count': len(problematic_entries),
        'clean_ratio': f"{(len(clean_entries)/len(df))*100:.1f}%",
        'clean_samples': clean_entries.head(10)[['gayo_word', 'estimated_pos']].to_dict('records'),
        'problematic_samples': problematic_entries.head(10)[['gayo_word', 'estimated_pos']].to_dict('records')
    }
    
    with open('data/output/correction_analysis.json', 'w', encoding='utf-8') as f:
        json.dump(analysis, f, indent=2, ensure_ascii=False)
    
    print(f"📈 Clean ratio: {analysis['clean_ratio']}")
    print("🎯 NEXT: Focus on cleaning the problematic entries")

if __name__ == "__main__":
    main()