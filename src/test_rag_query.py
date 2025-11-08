# src/test_rag_query.py
import requests
import json

def test_supabase_query():
    """Test query ke Supabase untuk RAG"""
    print("🔍 TESTING SUPABASE RAG QUERY")
    print("=" * 40)
    
    SUPABASE_URL = "https://reiayveqbmlvnsfkxcal.supabase.co"
    SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJlaWF5dmVxYm1sdm5zZmt4Y2FsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE4ODc0MjYsImV4cCI6MjA3NzQ2MzQyNn0.HYRXvPcX5Ttn18wuYpfSLoVBUoM6-2y1V1w3iBuUhVw"
    
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json"
    }
    
    # Simple text search (sebelum punya embeddings)
    query = "makan"
    url = f"{SUPABASE_URL}/rest/v1/gayo_knowledge_base"
    params = {
        "text": f"ilike.%{query}%",
        "select": "text,metadata,type"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        
        if response.status_code == 200:
            results = response.json()
            print(f"✅ Found {len(results)} results for '{query}':")
            for i, result in enumerate(results[:3]):
                print(f"   {i+1}. {result['text'][:100]}...")
            return True
        else:
            print(f"❌ Query failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Query error: {e}")
        return False

def main():
    test_supabase_query()

if __name__ == "__main__":
    main()