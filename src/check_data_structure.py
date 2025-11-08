# src/check_data_structure.py
import pandas as pd

def check_structure():
    print("🔍 CHECKING DATA STRUCTURE")
    print("=" * 40)
    
    df = pd.read_csv('data/output/enhanced_vocabulary.csv')
    print(f"📊 Shape: {df.shape}")
    print(f"📋 Columns: {list(df.columns)}")
    print(f"\n📝 First 5 rows:")
    print(df.head())
    print(f"\n📊 Data types:")
    print(df.dtypes)
    
    # Check for missing columns
    expected_cols = ['gayo_word', 'pos_tag', 'indonesian_meaning']
    for col in expected_cols:
        if col in df.columns:
            print(f"✅ {col}: PRESENT")
        else:
            print(f"❌ {col}: MISSING")

if __name__ == "__main__":
    check_structure()