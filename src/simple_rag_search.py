# src/simple_rag_search.py
import requests
import json

class GayoRAGSearch:
    def __init__(self, supabase_url, supabase_key):
        self.supabase_url = supabase_url
        self.supabase_key = supabase_key
        self.headers = {
            "apikey": supabase_key,
            "Authorization": f"Bearer {supabase_key}",
            "Content-Type": "application/json"
        }
    
    def search_vocabulary(self, query: str, limit: int = 5):
        """Search vocabulary dengan text matching"""
        url = f"{self.supabase_url}/rest/v1/gayo_knowledge_base"
        params = {
            "type": "eq.vocabulary",
            "text": f"ilike.%{query}%",
            "select": "text,metadata",
            "limit": str(limit)
        }
        
        try:
            response = requests.get(url, headers=self.headers, params=params)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Search error: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"Search exception: {e}")
            return []
    
    def search_grammar(self, query: str, limit: int = 3):
        """Search grammar rules"""
        url = f"{self.supabase_url}/rest/v1/gayo_knowledge_base"
        params = {
            "type": "eq.grammar_rule",
            "text": f"ilike.%{query}%", 
            "select": "text,metadata",
            "limit": str(limit)
        }
        
        try:
            response = requests.get(url, headers=self.headers, params=params)
            return response.json() if response.status_code == 200 else []
        except:
            return []
    
    def ask_gayo_question(self, question: str):
        """Simple Q&A system untuk bahasa Gayo"""
        print(f"🤖 GAYO AI ASSISTANT - Question: '{question}'")
        print("=" * 50)
        
        # Search vocabulary
        vocab_results = self.search_vocabulary(question, 3)
        
        # Search grammar
        grammar_results = self.search_grammar(question, 2)
        
        # Combine results
        all_results = vocab_results + grammar_results
        
        if all_results:
            print(f"🔍 Found {len(all_results)} relevant results:")
            
            for i, result in enumerate(all_results, 1):
                metadata = result.get('metadata', {})
                
                if metadata.get('type') == 'vocabulary':
                    print(f"\n{i}. 📚 VOCABULARY:")
                    print(f"   Kata: {metadata.get('gayo_word', 'N/A')}")
                    print(f"   Makna: {metadata.get('indonesian_meaning', 'N/A')}")
                    print(f"   POS: {metadata.get('pos_tag', 'N/A')}")
                    if metadata.get('cultural_context'):
                        print(f"   🏛️  Memiliki konteks budaya")
                
                elif metadata.get('type') == 'grammar_rule':
                    print(f"\n{i}. 📖 GRAMMAR:")
                    print(f"   Aturan: {result['text'][:100]}...")
            
            # Simple answer generation
            if vocab_results:
                first_word = vocab_results[0].get('metadata', {}).get('gayo_word')
                first_meaning = vocab_results[0].get('metadata', {}).get('indonesian_meaning')
                print(f"\n💡 ANSWER: Kata '{first_word}' dalam bahasa Gayo artinya '{first_meaning}'")
            else:
                print(f"\n💡 ANSWER: Berdasarkan pengetahuan tata bahasa Gayo: {grammar_results[0]['text'][:150]}...")
                
        else:
            print("❌ Maaf, saya belum memiliki informasi tentang pertanyaan tersebut.")
        
        return all_results

def main():
    # Setup RAG search
    SUPABASE_URL = "https://reiayveqbmlvnsfkxcal.supabase.co"
    SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJlaWF5dmVxYm1sdm5zZmt4Y2FsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE4ODc0MjYsImV4cCI6MjA3NzQ2MzQyNn0.HYRXvPcX5Ttn18wuYpfSLoVBUoM6-2y1V1w3iBuUhVw"
    
    rag = GayoRAGSearch(SUPABASE_URL, SUPABASE_KEY)
    
    # Test questions
    test_questions = [
        "makan",
        "tata bahasa",
        "kekasih", 
        "adat tradisi",
        "rumah"
    ]
    
    for question in test_questions:
        rag.ask_gayo_question(question)
        print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    main()