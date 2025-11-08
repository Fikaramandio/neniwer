# src/enhanced_rag_system.py
import requests
import json
from typing import List, Dict

class EnhancedGayoRAG:
    def __init__(self, supabase_url: str, supabase_key: str, hf_token: str = None):
        self.supabase_url = supabase_url
        self.supabase_key = supabase_key
        self.hf_token = hf_token
        self.headers = {
            "apikey": supabase_key,
            "Authorization": f"Bearer {supabase_key}",
            "Content-Type": "application/json"
        }
    
    def semantic_search(self, query: str, type_filter: str = None, limit: int = 10):
        """Enhanced search dengan filters dan better formatting"""
        url = f"{self.supabase_url}/rest/v1/gayo_knowledge_base"
        
        params = {
            "text": f"ilike.%{query}%",
            "select": "id,text,metadata,type",
            "limit": str(limit),
            "order": "id.asc"  # Basic ordering - nanti bisa pakai vector similarity
        }
        
        if type_filter:
            params["type"] = f"eq.{type_filter}"
        
        try:
            response = requests.get(url, headers=self.headers, params=params)
            
            if response.status_code == 200:
                return self._format_results(response.json(), query)
            else:
                print(f"Search error: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"Search exception: {e}")
            return []
    
    def _format_results(self, results: List[Dict], query: str) -> List[Dict]:
        """Format results untuk display yang lebih baik"""
        formatted_results = []
        
        for result in results:
            metadata = result.get('metadata', {})
            formatted_result = {
                'id': result.get('id'),
                'type': result.get('type'),
                'gayo_word': metadata.get('gayo_word', ''),
                'indonesian_meaning': metadata.get('indonesian_meaning', ''),
                'pos_tag': metadata.get('pos_tag', ''),
                'cultural_context': metadata.get('cultural_context', False),
                'full_text': result.get('text', ''),
                'relevance_score': self._calculate_relevance(result, query)
            }
            formatted_results.append(formatted_result)
        
        # Sort by relevance
        formatted_results.sort(key=lambda x: x['relevance_score'], reverse=True)
        return formatted_results
    
    def _calculate_relevance(self, result: Dict, query: str) -> float:
        """Simple relevance scoring"""
        metadata = result.get('metadata', {})
        text = result.get('text', '').lower()
        query = query.lower()
        
        score = 0.0
        
        # Exact word match in gayo_word
        if metadata.get('gayo_word', '').lower() == query:
            score += 3.0
        
        # Query in gayo_word
        elif query in metadata.get('gayo_word', '').lower():
            score += 2.0
        
        # Query in meaning
        elif query in metadata.get('indonesian_meaning', '').lower():
            score += 1.5
        
        # Query in full text
        elif query in text:
            score += 1.0
        
        # Cultural context bonus
        if metadata.get('cultural_context'):
            score += 0.5
        
        return score
    
    def ask_question(self, question: str, show_details: bool = True):
        """Enhanced Q&A dengan better formatting"""
        print(f"🤖 GAYO AI ASSISTANT - Question: '{question}'")
        print("=" * 60)
        
        # Search for relevant knowledge
        results = self.semantic_search(question, limit=8)
        
        if not results:
            print("❌ Maaf, saya belum memiliki informasi tentang pertanyaan tersebut.")
            return []
        
        if show_details:
            print(f"🔍 Menemukan {len(results)} hasil relevan:")
            
            # Group by type
            vocab_results = [r for r in results if r['type'] == 'vocabulary']
            grammar_results = [r for r in results if r['type'] == 'grammar_rule']
            example_results = [r for r in results if r['type'] == 'example_sentence']
            
            # Display vocabulary results
            if vocab_results:
                print(f"\n📚 KOSAKATA ({len(vocab_results)} hasil):")
                for i, result in enumerate(vocab_results[:5], 1):
                    print(f"   {i}. {result['gayo_word']} - {result['indonesian_meaning']}")
                    if result['pos_tag']:
                        print(f"      📍 {result['pos_tag']}")
                    if result['cultural_context']:
                        print(f"      🏛️  Memiliki konteks budaya")
                    print(f"      ⭐ Relevansi: {result['relevance_score']:.1f}")
            
            # Display grammar results
            if grammar_results:
                print(f"\n📖 TATA BAHASA ({len(grammar_results)} hasil):")
                for i, result in enumerate(grammar_results[:3], 1):
                    print(f"   {i}. {result['full_text'][:80]}...")
            
            # Generate intelligent response
            best_result = results[0]
            if best_result['type'] == 'vocabulary':
                print(f"\n💡 JAWABAN: Dalam bahasa Gayo, '{best_result['gayo_word']}' berarti '{best_result['indonesian_meaning']}'")
                if best_result['cultural_context']:
                    print(f"   🎯 Konteks budaya: Kata ini memiliki makna budaya khusus")
            else:
                print(f"\n💡 JAWABAN: {best_result['full_text'][:150]}...")
        
        return results

def main():
    # Setup enhanced RAG
    SUPABASE_URL = "https://reiayveqbmlvnsfkxcal.supabase.co"
    SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJlaWF5dmVxYm1sdm5zZmt4Y2FsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE4ODc0MjYsImV4cCI6MjA3NzQ2MzQyNn0.HYRXvPcX5Ttn18wuYpfSLoVBUoM6-2y1V1w3iBuUhVw"
    
    rag = EnhancedGayoRAG(SUPABASE_URL, SUPABASE_KEY)
    
    # Test berbagai jenis pertanyaan
    test_questions = [
        "makan",
        "rumah",
        "tradisi",
        "kekasih", 
        "tata bahasa kalimat",
        "adat istiadat"
    ]
    
    print("🧪 ENHANCED RAG SYSTEM TEST")
    print("=" * 50)
    
    for question in test_questions:
        rag.ask_question(question)
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()