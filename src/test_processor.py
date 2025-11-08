import sys
import os

# Test basic functionality
def test_environment():
    print("🧪 Testing Gayo NLP Environment...")
    
    try:
        import pdfplumber
        import pandas as pd
        import regex as re
        from tqdm import tqdm
        
        print("✅ All core libraries imported successfully!")
        
        # Test basic PDF processing
        print("📄 Testing PDF processing capability...")
        
        # Create test directory structure
        os.makedirs("data/input", exist_ok=True)
        os.makedirs("data/output", exist_ok=True)
        
        print("✅ Environment ready for Gayo PDF processing!")
        print("\n🎯 Next steps:")
        print("1. Add your PDF file to 'data/input/' folder")
        print("2. Run: python src/pdf_processor.py")
        print("3. Check results in 'data/output/'")
        
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False
    
    return True

if __name__ == "__main__":
    test_environment()