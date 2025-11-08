# src/quick_review_tool.py - FIXED VERSION
import pandas as pd
import json

def create_quick_review():
    """Buat file untuk quick manual review oleh native speaker"""
    
    try:
        # Load problematic entries dari file yang sudah ada
        problematic_df = pd.read_csv('data/output/needs_correction.csv')
        print(f"📊 Loaded problematic entries: {len(problematic_df)}")
    except FileNotFoundError:
        print("❌ File needs_correction.csv belum ada. Jalankan systematic_correction.py dulu.")
        return
    
    # Ambil sample 50 entries untuk review cepat
    review_sample = problematic_df.head(50).copy()
    
    # Tambahkan kolom untuk manual review
    review_sample['is_gayo_word'] = ''  # ✅ or ❌
    review_sample['correct_gayo_word'] = ''  # Jika ada koreksi
    review_sample['notes'] = ''
    
    # Save review template - OVERWRITE existing file
    review_sample.to_csv('data/output/quick_review_template.csv', index=False)
    
    print("🎯 QUICK REVIEW TOOL CREATED")
    print("=" * 40)
    print(f"📋 Sample size: {len(review_sample)} entries")
    print("💾 File: data/output/quick_review_template.csv")
    print("\n📝 INSTRUCTIONS:")
    print("1. Buka file CSV di Excel/Google Sheets")
    print("2. Isi kolom 'is_gayo_word': ✅ untuk kata Gayo asli, ❌ untuk English")
    print("3. Isi 'correct_gayo_word' jika ada koreksi")
    print("4. Tambahkan notes jika perlu")
    print("5. Save dan kirim kembali untuk processing")

if __name__ == "__main__":
    create_quick_review()