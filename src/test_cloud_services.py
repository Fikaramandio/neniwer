# src/test_cloud_services_final.py
import requests
import json

def test_hugging_face():
    """Test Hugging Face API dengan parameters yang benar"""
    print("🧪 TESTING HUGGING FACE API (CORRECT PARAMS)")
    
    HF_TOKEN = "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"
    
    # Gunakan endpoint dan parameters yang benar
    url = "https://router.huggingface.co/hf-inference/models/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    
    try:
        response = requests.post(
            url,
            headers=headers,
            json={"inputs": {"sentences": ["kata gayo untuk makan"]}, "wait_for_model": True}
        )
        
        if response.status_code == 200:
            embeddings = response.json()
            print(f"✅ Hugging Face: SUCCESS - {len(embeddings)} embeddings")
            return True
        else:
            print(f"❌ Hugging Face: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Hugging Face Error: {e}")
        return False

def test_supabase():
    """Test Supabase connection"""
    print("🧪 TESTING SUPABASE CONNECTION")
    
    SUPABASE_URL = "https://reiayveqbmlvnsfkxcal.supabase.co"
    SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJlaWF5dmVxYm1sdm5zZmt4Y2FsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE4ODc0MjYsImV4cCI6MjA3NzQ2MzQyNn0.HYRXvPcX5Ttn18wuYpfSLoVBUoM6-2y1V1w3iBuUhVw"
    
    try:
        response = requests.get(
            f"{SUPABASE_URL}/rest/v1/",
            headers={
                "apikey": SUPABASE_KEY,
                "Authorization": f"Bearer {SUPABASE_KEY}"
            }
        )
        
        if response.status_code == 200:
            print("✅ Supabase: SUCCESS - Connected to project")
            return True
        else:
            print(f"❌ Supabase: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Supabase Error: {e}")
        return False

def main():
    print("☁️ TESTING CLOUD SERVICES (FINAL FIX)")
    print("=" * 50)
    
    hf_ok = test_hugging_face()
    sb_ok = test_supabase()
    
    print(f"\n📊 TEST RESULTS:")
    print(f"   Hugging Face: {'✅ READY' if hf_ok else '❌ FAILED'}")
    print(f"   Supabase: {'✅ READY' if sb_ok else '❌ FAILED'}")

if __name__ == "__main__":
    main()