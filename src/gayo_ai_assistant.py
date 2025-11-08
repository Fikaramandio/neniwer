# src/gayo_ai_assistant.py
import pandas as pd
import json
from semantic_search import GayoSemanticSearch

class GayoAIAssistant:
    def __init__(self):
        self.search_system = GayoSemanticSearch()
        self.clean_data = pd.read_csv('data/output/cleaned_vocabulary.csv')
    
    def answer_question(self, question: str):
        """Answer questions tentang bahasa dan budaya Gayo"""
        
        # Semantic search untuk relevant knowledge
        search_results = self.search_system.search(question, n_results=3)
        
        # Build context dari search results
        context = self._build_context(search_results)
        
        # Generate answer (simple rule-based dulu)
        answer = self._generate_answer(question, context, search_results)
        
        return {
            'question': question,
            'answer': answer,
            'sources': search_results['metadatas'][0] if search_results['metadatas'] else [],
            'context_used': context
        }
    
    def _build_context(self, search_results):
        """Build context dari search results"""
        context = ""
        if search_results['documents']:
            for doc in search_results['documents'][0]:
                context += doc + "\n"
        return context
    
    def _generate_answer(self, question, context, search_results):
        """Generate answer berdasarkan context"""
        question_lower = question.lower()
        
        # Simple rule-based responses
        if 'apa arti' in question_lower or 'what does' in question_lower:
            return self._handle_translation_query(question, search_results)
        elif 'berapa banyak' in question_lower or 'how many' in question_lower:
            return f"Saat ini knowledge base memiliki {len(self.clean_data)} entri kata Gayo yang sudah divalidasi."
        else:
            return self._handle_general_query(question, context, search_results)
    
    def _handle_translation_query(self, question, search_results):
        """Handle translation queries"""
        if search_results['metadatas']:
            first_result = search_results['metadatas'][0][0]
            return f"Kata Gayo '{first_result['gayo_word']}' artinya: {first_result['translation']}"
        else:
            return "Maaf, saya belum tahu terjemahan kata tersebut dalam knowledge base saat ini."
    
    def _handle_general_query(self, question, context, search_results):
        """Handle general queries"""
        if context:
            return f"Berdasarkan knowledge base: {context[:200]}..."
        else:
            return "Maaf, saya belum memiliki informasi yang cukup untuk menjawab pertanyaan tersebut."

def main():
    assistant = GayoAIAssistant()
    
    print("🤖 GAYO AI ASSISTANT - Early Prototype")
    print("=" * 45)
    print("Fitur: Terjemahan, Pencarian Semantic, Q&A Basic")
    print("Type 'exit' to quit\n")
    
    while True:
        question = input("🙋 Question: ").strip()
        
        if question.lower() == 'exit':
            break
            
        if not question:
            continue
            
        response = assistant.answer_question(question)
        
        print(f"\n🤖 Answer: {response['answer']}")
        
        if response['sources']:
            print("\n📚 Sources:")
            for source in response['sources']:
                print(f"   • {source['gayo_word']} - {source['translation']}")

if __name__ == "__main__":
    main()