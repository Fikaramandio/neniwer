# src/integrate_existing_data.py
import pandas as pd
import json

def integrate_phase1_data():
    """Integrasi data yang sudah diproses"""
    print("🔄 INTEGRATING EXISTING DATA FOR AI TRAINING")
    print("=" * 50)
    
    # Load data yang sudah ada
    markdown_vocab = pd.read_csv("data/processed/markdown_final/gayo_vocabulary.csv")
    grammar_rules = pd.read_csv("data/output/grammar_rules.csv") 
    interlinear_examples = pd.read_csv("data/output/interlinear_examples.csv")
    
    print(f"📚 Data Sources:")
    print(f"   Markdown Vocabulary: {len(markdown_vocab)} entries")
    print(f"   Grammar Rules: {len(grammar_rules)} entries")
    print(f"   Interlinear Examples: {len(interlinear_examples)} entries")
    
    # Enhanced dataset untuk AI
    enhanced_data = []
    
    # Add markdown vocabulary
    for _, row in markdown_vocab.iterrows():
        enhanced_data.append({
            'type': 'vocabulary',
            'source': 'markdown',
            'gayo_word': row['gayo_word'],
            'pos_tag': row.get('pos_tag'),
            'indonesian_meaning': row.get('indonesian_meaning'),
            'example_count': row.get('example_count', 0),
            'has_cultural_context': row.get('has_cultural_context', False),
            'quality': 'high_cultural'
        })
    
    # Add grammar rules
    for _, row in grammar_rules.iterrows():
        enhanced_data.append({
            'type': 'grammar_rule', 
            'source': 'grammar_pdf',
            'content': row.get('rule', ''),
            'category': row.get('category', ''),
            'examples': row.get('examples', ''),
            'quality': 'high_technical'
        })
    
    # Save integrated dataset
    integrated_df = pd.DataFrame(enhanced_data)
    output_path = "data/processed/integrated_ai_dataset.csv"
    integrated_df.to_csv(output_path, index=False, encoding='utf-8')
    
    print(f"\n🎉 INTEGRATED DATASET CREATED!")
    print(f"💾 Total entries: {len(integrated_df)}")
    print(f"📊 By type:")
    print(f"   Vocabulary: {len(markdown_vocab)}")
    print(f"   Grammar: {len(grammar_rules)}")
    print(f"💾 Saved: {output_path}")
    
    return integrated_df

if __name__ == "__main__":
    integrate_phase1_data()