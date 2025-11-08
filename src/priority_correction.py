# src/priority_correction.py - FIXED VERSION
import pandas as pd
import json

def create_correction_priority():
    """Buat prioritas koreksi berdasarkan impact ke AI training"""
    
    try:
        # Load problematic data dari file yang sudah ada
        problematic_df = pd.read_csv('data/output/needs_correction.csv')
        print(f"📊 Loaded problematic entries: {len(problematic_df)}")
    except FileNotFoundError:
        print("❌ File needs_correction.csv belum ada. Jalankan systematic_correction.py dulu.")
        return
    
    # Priority rules
    def calculate_priority(row):
        word = str(row['gayo_word']).lower()
        
        # HIGH PRIORITY: Common English words yang dangerous untuk AI
        common_english = {'the', 'and', 'of', 'to', 'in', 'a', 'is', 'that'}
        if word in common_english:
            return 'HIGH'
        
        # MEDIUM PRIORITY: Linguistic terms yang confusing
        linguistic_terms = {'noun', 'verb', 'adjective', 'pronoun'}
        if word in linguistic_terms:
            return 'MEDIUM'
            
        # LOW PRIORITY: Short words yang mungkin valid
        if len(word) <= 2:
            return 'LOW'
            
        return 'MEDIUM'
    
    problematic_df['priority'] = problematic_df.apply(calculate_priority, axis=1)
    
    # Save prioritized list - OVERWRITE existing files
    priority_groups = problematic_df.groupby('priority')
    
    print("🎯 CORRECTION PRIORITY ANALYSIS")
    print("=" * 40)
    for priority, group in priority_groups:
        print(f"{priority}: {len(group)} entries")
    
    # Save files by priority - OVERWRITE
    for priority in ['HIGH', 'MEDIUM', 'LOW']:
        group = problematic_df[problematic_df['priority'] == priority]
        if len(group) > 0:
            group.to_csv(f'data/output/correction_priority_{priority}.csv', index=False)
            print(f"💾 Saved: correction_priority_{priority}.csv ({len(group)} entries)")

if __name__ == "__main__":
    create_correction_priority()