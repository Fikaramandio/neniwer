# src/setup_rag_system.py
import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer
import json

class GayoRAGSystem:
    def __init__(self):
        self.embedding_model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
        self.chroma_client = chromadb.PersistentClient(path="data/vector_db")
        self.collection = self.chroma_client.get_or_create_collection(name="gayo_knowledge")
    
    def load_clean_data(self):
        """Load 459 clean entries untuk AI training"""
        df = pd.read_csv('data/output/cleaned_vocabulary.csv')
        print(f"📊 Loading {len(df)} clean Gayo entries...")
        return df
    
    def create_embeddings(self, df):
        """Create vector embeddings untuk knowledge base"""
        documents = []
        metadatas = []
        ids = []
        
        for idx, row in df.iterrows():
            # Create context-rich documents
            doc_text = f"Gayo word: {row['gayo_word']}. Translation: {row['translation']}. POS: {row['estimated_pos']}"
            
            documents.append(doc_text)
            metadatas.append({
                'gayo_word': row['gayo_word'],
                'translation': row['translation'],
                'pos': row['estimated_pos'],
                'source': 'cleaned_vocabulary'
            })
            ids.append(f"word_{idx}")
        
        # Create embeddings
        embeddings = self.embedding_model.encode(documents).tolist()
        
        # Add to vector database
        self.collection.add(
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        
        print(f"✅ Added {len(documents)} entries to vector database")
        return len(documents)

def main():
    print("🚀 SETTING UP GAYO RAG SYSTEM")
    print("=" * 50)
    
    # Initialize RAG system
    rag_system = GayoRAGSystem()
    
    # Load clean data
    clean_data = rag_system.load_clean_data()
    
    # Create embeddings and populate vector DB
    count = rag_system.create_embeddings(clean_data)
    
    print(f"🎉 RAG SYSTEM READY!")
    print(f"📊 Vector database populated with {count} Gayo entries")
    print("💾 Location: data/vector_db/")

if __name__ == "__main__":
    main()