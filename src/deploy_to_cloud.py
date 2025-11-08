# src/deploy_clean_data.py
import pandas as pd
import requests
import json
import os
import time

def clean_dataframe(df):
    """Clean dataframe dari NaN values"""
    print("🧹 CLEANING DATA FROM NaN VALUES...")
    
    # Replace NaN dengan empty string atau False
    df_clean = df.copy()
    
    # String columns
    string_columns = ['gayo_word', 'indonesian_meaning', 'pos_tag', 'rule', 'category', 
                     'examples', 'gayo_sentence', 'translation', 'gloss']
    
    for col in string_columns:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna('')
    
    # Boolean columns
    if 'has_cultural_context' in df_clean.columns:
        df_clean['has_cultural_context'] = df_clean['has_cultural_context'].fillna(False)
    
    # Numeric columns
    if 'example_count' in df_clean.columns:
        df_clean['example_count'] = df_clean['example_count'].fillna(0)
    
    print(f"✅ Data cleaned: {len(df_clean)} entries")
    return df_clean

def deploy_to_supabase():
    """Deploy clean data ke Supabase"""
    print("🚀 DEPLOYING CLEAN DATA TO SUPABASE")
    print("=" * 50)
    
    # Load dan clean data
    df = pd.read_csv("data/processed/integrated_ai_dataset.csv")
    df_clean = clean_dataframe(df)
    
    # Prepare data untuk Supabase
    records = []
    
    for i, row in df_clean.iterrows():
        # Create text content
        if row['type'] == 'vocabulary':
            text = f"KATA GAYO: {row.get('gayo_word', '')}. Makna Indonesia: {row.get('indonesian_meaning', '')}. Kelas Kata: {row.get('pos_tag', '')}. Konteks Budaya: {'Ya' if row.get('has_cultural_context') else 'Tidak'}"
        elif row['type'] == 'grammar_rule':
            text = f"TATA BAHASA GAYO: {row.get('rule', '')}. Kategori: {row.get('category', '')}. Contoh: {row.get('examples', '')}"
        else:
            text = f"CONTOH KALIMAT: {row.get('gayo_sentence', '')}. Terjemahan: {row.get('translation', '')}. Analisis: {row.get('gloss', '')}"
        
        # Prepare record - pastikan semua values JSON serializable
        record = {
            "text": text,
            "metadata": {
                "type": str(row['type']),
                "gayo_word": str(row.get('gayo_word', '')),
                "indonesian_meaning": str(row.get('indonesian_meaning', '')),
                "pos_tag": str(row.get('pos_tag', '')),
                "cultural_context": bool(row.get('has_cultural_context', False)),
                "example_count": int(row.get('example_count', 0)),
                "source": "integrated_dataset"
            },
            "type": str(row['type'])
        }
        records.append(record)
    
    # Supabase configuration
    SUPABASE_URL = "https://reiayveqbmlvnsfkxcal.supabase.co"
    SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJlaWF5dmVxYm1sdm5zZmt4Y2FsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE4ODc0MjYsImV4cCI6MjA3NzQ2MzQyNn0.HYRXvPcX5Ttn18wuYpfSLoVBUoM6-2y1V1w3iBuUhVw"
    
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=minimal"
    }
    
    # Insert ke Supabase dalam batches kecil
    batch_size = 10
    successful = 0
    
    for i in range(0, len(records), batch_size):
        batch = records[i:i+batch_size]
        url = f"{SUPABASE_URL}/rest/v1/gayo_knowledge_base"
        
        try:
            response = requests.post(url, headers=headers, json=batch)
            
            if response.status_code in [200, 201]:
                successful += len(batch)
                print(f"✅ Batch {i//batch_size + 1} deployed - {len(batch)} entries")
            else:
                print(f"❌ Batch {i//batch_size + 1} failed: {response.status_code}")
                # Debug info
                print(f"   First record: {json.dumps(batch[0])[:100]}...")
                
        except Exception as e:
            print(f"❌ Batch {i//batch_size + 1} exception: {e}")
        
        time.sleep(0.3)  # Rate limiting
    
    print(f"\n🎉 DEPLOYMENT COMPLETE!")
    print(f"📊 Successfully deployed: {successful}/{len(records)} entries")
    
    # Create backup directory jika tidak ada
    os.makedirs("data/cloud_upload", exist_ok=True)
    
    # Save backup
    backup_path = "data/cloud_upload/deployment_backup.json"
    with open(backup_path, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Backup saved: {backup_path}")
    return successful

def main():
    deploy_to_supabase()

if __name__ == "__main__":
    main()