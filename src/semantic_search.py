# src/semantic_search.py
import chromadb
from sentence_transformers import SentenceTransformer

class GayoSemanticSearch:
    def __init__(self):
        self.embedding_model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
        self.chroma_client = chromadb.PersistentClient(path="data/vector_db")
        self.collection = self.chroma_client.get_collection("gayo_knowledge")
    
    def search(self, query: str, n_results: int = 5):
        """Semantic search dalam knowledge base Gayo"""
        # Create query embedding
        query_embedding = self.embedding_model.encode([query]).tolist()
        
        # Search in vector database
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )
        
        return results
    
    def interactive_search(self):
        """Interactive search interface"""
        print("🔍 GAYO SEMANTIC SEARCH - Type 'exit' to quit")
        print("=" * 40)
        
        while True:
            query = input("\n🎯 Enter search query: ").strip()
            
            if query.lower() == 'exit':
                break
                
            if not query:
                continue
                
            print(f"\nSearching for: '{query}'")
            results = self.search(query)
            
            if results['documents']:
                for i, doc in enumerate(results['documents'][0]):
                    metadata = results['metadatas'][0][i]
                    print(f"\n{i+1}. 📖 {doc}")
                    print(f"   🏷️  Word: {metadata['gayo_word']} | POS: {metadata['pos']}")
                    print(f"   🔍 Similarity: {results['distances'][0][i]:.3f}")
            else:
                print("❌ No results found")

def main():
    search_system = GayoSemanticSearch()
    search_system.interactive_search()

if __name__ == "__main__":
    main()