import pandas as pd
import json
from pathlib import Path

class GayoDataCorrector:
    def __init__(self, data_dir="data/full_book"):
        self.data_dir = Path(data_dir)
        self.corrections_applied = []
    
    def load_data(self):
        """Load data yang perlu dikoreksi"""
        print("📂 Loading data untuk koreksi...")
        
        self.vocabulary = pd.read_csv(self.data_dir / "vocabulary_entries.csv")
        self.examples = pd.read_csv(self.data_dir / "interlinear_examples.csv")
        
        print(f"   📚 Vocabulary: {len(self.vocabulary)} entries")
        print(f"   📖 Examples: {len(self.examples)} items")
    
    def apply_vocabulary_corrections(self):
        """Apply koreksi vocabulary dari Najla"""
        print("\n🎯 Applying vocabulary corrections...")
        
        # Koreksi spesifik dari Najla
        corrections = {
            # Format: kata_salah → kata_benar
            "sara ron": "sara run",
            "mu-nipi": "munipi",
            "ron": "run"
        }
        
        for wrong, correct in corrections.items():
            mask = self.vocabulary['gayo_word'].str.contains(wrong, na=False)
            count = mask.sum()
            
            if count > 0:
                self.vocabulary.loc[mask, 'gayo_word'] = self.vocabulary.loc[mask, 'gayo_word'].str.replace(wrong, correct)
                self.corrections_applied.append(f"Fixed {count} instances of '{wrong}' → '{correct}'")
                print(f"   ✅ '{wrong}' → '{correct}': {count} entries")
    
    def apply_example_corrections(self):
        """Apply koreksi contoh kalimat dari Najla"""
        print("\n📝 Applying example corrections...")
        
        # Koreksi kalimat dari validasi sebelumnya
        example_corrections = {
            "emJunuh": "mutunuh",
            "enJuen": "Senuen",
            "mu-jerang": "mujerang", 
            "gule=ni": "gule ni",
            "p-awe-awe": "peawe-awe"
        }
        
        for wrong, correct in example_corrections.items():
            # Koreksi di kolom gayo_text
            mask = self.examples['gayo_text'].str.contains(wrong, na=False)
            count = mask.sum()
            
            if count > 0:
                self.examples.loc[mask, 'gayo_word'] = self.examples.loc[mask, 'gayo_text'].str.replace(wrong, correct)
                self.corrections_applied.append(f"Fixed {count} instances in examples: '{wrong}' → '{correct}'")
                print(f"   ✅ Examples: '{wrong}' → '{correct}': {count} entries")
    
    def remove_english_entries(self):
        """Hapus vocabulary entries yang English"""
        print("\n🗑️ Removing English entries...")
        
        english_words = ['both', 'then', 'of', 'and', 'the', 'is', 'in', 'to']
        
        pattern = '|'.join(english_words)
        mask = self.vocabulary['gayo_word'].str.contains(pattern, case=False, na=False)
        
        english_count = mask.sum()
        self.vocabulary = self.vocabulary[~mask]
        
        self.corrections_applied.append(f"Removed {english_count} English entries")
        print(f"   ✅ Removed {english_count} English entries")
    
    def add_cultural_notes(self):
        """Tambahkan cultural notes dari koreksi Najla"""
        print("\n🏛️ Adding cultural notes...")
        
        cultural_notes = {
            "mersah": "tempat ibadah tradisional Gayo, lebih kecil dari mesjid",
            "urum": "digunakan untuk menyatakan 'dengan', contoh: ayah urum ine",
            "run": "kelompok atau kawanan (sebelumnya ditulis 'ron')",
            "munipi": "bermimpi (bentuk natural dari mu-nipi)"
        }
        
        # Tambahkan kolom cultural_notes jika belum ada
        if 'cultural_notes' not in self.vocabulary.columns:
            self.vocabulary['cultural_notes'] = ""
        
        for word, note in cultural_notes.items():
            mask = self.vocabulary['gayo_word'] == word
            if mask.any():
                self.vocabulary.loc[mask, 'cultural_notes'] = note
                print(f"   ✅ Added cultural note for '{word}'")
    
    def save_corrected_data(self):
        """Save data yang sudah dikoreksi"""
        print("\n💾 Saving corrected data...")
        
        # Buat folder corrected
        corrected_dir = self.data_dir / "corrected"
        corrected_dir.mkdir(exist_ok=True)
        
        # Save vocabulary
        self.vocabulary.to_csv(corrected_dir / "corrected_vocabulary.csv", index=False, encoding='utf-8')
        
        # Save examples
        self.examples.to_csv(corrected_dir / "corrected_examples.csv", index=False, encoding='utf-8')
        
        # Save corrections log
        corrections_log = {
            "timestamp": pd.Timestamp.now().isoformat(),
            "total_corrections": len(self.corrections_applied),
            "corrections_applied": self.corrections_applied,
            "final_vocabulary_count": len(self.vocabulary),
            "final_examples_count": len(self.examples)
        }
        
        with open(corrected_dir / "corrections_log.json", 'w', encoding='utf-8') as f:
            json.dump(corrections_log, f, ensure_ascii=False, indent=2)
        
        print(f"   ✅ Corrected vocabulary: {len(self.vocabulary)} entries")
        print(f"   ✅ Corrected examples: {len(self.examples)} items")
        print(f"   ✅ Corrections log: {len(self.corrections_applied)} corrections applied")
        print(f"   💾 Saved to: {corrected_dir}/")
    
    def run_all_corrections(self):
        """Jalankan semua koreksi"""
        self.load_data()
        self.apply_vocabulary_corrections()
        self.apply_example_corrections() 
        self.remove_english_entries()
        self.add_cultural_notes()
        self.save_corrected_data()

def main():
    """Main function untuk apply koreksi"""
    print("🚀 APPLYING NATIVE SPEAKER CORRECTIONS")
    print("="*50)
    
    corrector = GayoDataCorrector()
    corrector.run_all_corrections()
    
    print("\n" + "="*50)
    print("🎉 CORRECTIONS COMPLETED!")
    print("="*50)
    print("📊 RESULTS:")
    for correction in corrector.corrections_applied:
        print(f"   ✅ {correction}")
    print("\n🚀 AI sekarang akan belajar dari data yang BENAR!")

if __name__ == "__main__":
    main()