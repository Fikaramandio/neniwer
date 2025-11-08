# /home/najla/projects/gayo-nlp/src/process_markdown_batch.py
import os
import pandas as pd
import json
import re
from pathlib import Path
from tqdm import tqdm
import numpy as np

def main():
    print("🚀 GAYO MARKDOWN PROCESSOR - FINAL STABLE VERSION")
    print("=" * 60)
    
    try:
        # Paths di WSL environment
        markdown_dir = "data/input/markdown"
        output_dir = "data/processed/markdown_final"
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Get markdown files
        md_files = list(Path(markdown_dir).glob("*.md"))
        print(f"📁 Found {len(md_files)} markdown files")
        
        all_data = []
        error_count = 0
        
        # Process dengan progress bar
        for file_path in tqdm(md_files, desc="Processing files"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                word_data = extract_word_data(content, file_path)
                all_data.append(word_data)
                
            except Exception as e:
                error_count += 1
                if error_count <= 5:
                    print(f"❌ Error with {file_path.name}: {e}")
        
        print(f"\n📊 PROCESSING SUMMARY:")
        print(f"   ✅ Successfully processed: {len(all_data)} files")
        print(f"   ❌ Errors encountered: {error_count} files")
        
        # Create DataFrame
        df = pd.DataFrame(all_data)
        
        # Save CSV
        csv_path = f"{output_dir}/gayo_vocabulary.csv"
        df.to_csv(csv_path, index=False, encoding='utf-8')
        
        # Save JSON dengan manual type conversion
        json_path = f"{output_dir}/gayo_vocabulary.json"
        with open(json_path, 'w', encoding='utf-8') as f:
            # Convert semua values ke Python native types
            json_safe_data = []
            for item in all_data:
                safe_item = {}
                for key, value in item.items():
                    if pd.isna(value):  # Handle NaN values
                        safe_item[key] = None
                    elif hasattr(value, 'item'):  # numpy/pandas types
                        safe_item[key] = value.item()
                    elif isinstance(value, (np.integer, np.floating)):
                        safe_item[key] = int(value) if isinstance(value, np.integer) else float(value)
                    else:
                        safe_item[key] = value
                json_safe_data.append(safe_item)
            
            json.dump(json_safe_data, f, indent=2, ensure_ascii=False)
        
        # Verify files
        if os.path.exists(csv_path) and os.path.exists(json_path):
            print(f"✅ OUTPUT FILES CREATED:")
            print(f"   📄 CSV: {csv_path} ({os.path.getsize(csv_path)} bytes)")
            print(f"   📄 JSON: {json_path} ({os.path.getsize(json_path)} bytes)")
        else:
            print("❌ OUTPUT FILES NOT CREATED!")
            return
        
        # Generate statistics
        generate_detailed_statistics(df, output_dir)
        
        print(f"\n🎉 PROCESSING COMPLETED SUCCESSFULLY!")
        print(f"📍 All files saved in: {output_dir}")
        
    except Exception as e:
        print(f"💥 CRITICAL ERROR: {e}")
        import traceback
        traceback.print_exc()

def extract_word_data(content, file_path):
    """Extract word data dari markdown content"""
    word_data = {
        'source_file': file_path.name,
        'gayo_word': file_path.stem,
    }
    
    # Basic pattern matching
    patterns = {
        'pos_tag': r'\*\*Kelas kata\*\*:\s*([^\n]+)',
        'indonesian_meaning': r'\*\*Makna\*\*:\s*([^\n]+)',
    }
    
    for key, pattern in patterns.items():
        match = re.search(pattern, content)
        if match:
            word_data[key] = match.group(1).strip()
    
    # Count examples - improved pattern
    example_patterns = [
        r'\d+\.\s*\*\*\*(.*?):\*\*\*\s*"(.*?)"',
        r'\d+\.\s*\*\*\*(.*?)\*\*\*\s*"(.*?)"',
        r'\d+\.\s*[*]{3}(.*?)[*]{3}\s*"(.*?)"',
        r'\d+\.\s*[*]{2}(.*?)[*]{2}\s*"(.*?)"'
    ]
    
    examples = []
    for pattern in example_patterns:
        found = re.findall(pattern, content)
        examples.extend(found)
    
    word_data['example_count'] = len(examples)
    
    # Cultural context
    cultural_keywords = ['budaya', 'tradisi', 'adat', 'konteks budaya']
    word_data['has_cultural_context'] = any(
        keyword in content.lower() for keyword in cultural_keywords
    )
    
    return word_data

def generate_detailed_statistics(df, output_dir):
    """Generate detailed statistics dengan manual type handling"""
    total = len(df)
    
    print(f"\n📈 DETAILED STATISTICS:")
    print(f"   📊 Total entries: {total}")
    
    # Manual statistics calculation
    stats = {'total_entries': int(total)}
    
    # POS tags
    if 'pos_tag' in df.columns:
        pos_count = int(df['pos_tag'].notna().sum())
        stats['with_pos_tag'] = pos_count
        print(f"   📝 With POS tag: {pos_count} ({pos_count/total*100:.1f}%)")
    
    # Indonesian meaning
    if 'indonesian_meaning' in df.columns:
        meaning_count = int(df['indonesian_meaning'].notna().sum())
        stats['with_indonesian_meaning'] = meaning_count
        print(f"   🇮🇩 With Indonesian meaning: {meaning_count} ({meaning_count/total*100:.1f}%)")
    
    # Examples
    if 'example_count' in df.columns:
        example_count = int((df['example_count'] > 0).sum())
        stats['with_examples'] = example_count
        print(f"   💬 With examples: {example_count} ({example_count/total*100:.1f}%)")
    
    # Cultural context
    if 'has_cultural_context' in df.columns:
        culture_count = int(df['has_cultural_context'].sum())
        stats['with_cultural_context'] = culture_count
        print(f"   🏛️  With cultural context: {culture_count} ({culture_count/total*100:.1f}%)")
    
    # Quality assessment
    complete_mask = (
        df['pos_tag'].notna() if 'pos_tag' in df.columns else False
    ) & (
        df['indonesian_meaning'].notna() if 'indonesian_meaning' in df.columns else False
    ) & (
        (df['example_count'] > 0) if 'example_count' in df.columns else False
    )
    
    complete_count = int(complete_mask.sum())
    stats['complete_entries'] = complete_count
    
    print(f"\n🎯 DATA QUALITY ASSESSMENT:")
    print(f"   ⭐ Complete entries (POS + Meaning + Examples): {complete_count} ({complete_count/total*100:.1f}%)")
    
    if complete_count >= 100:
        print(f"   📈 Good for AI training: ✅ YES - {complete_count} quality entries")
    elif complete_count >= 50:
        print(f"   📈 Good for AI training: ⚠️  MINIMAL - {complete_count} quality entries")
    else:
        print(f"   📈 Good for AI training: ❌ INSUFFICIENT - only {complete_count} quality entries")
    
    # Save statistics dengan manual type conversion
    stats_path = f"{output_dir}/processing_stats.json"
    with open(stats_path, 'w', encoding='utf-8') as f:
        # Ensure all values are JSON serializable
        safe_stats = {k: int(v) if isinstance(v, (np.integer)) else v 
                     for k, v in stats.items()}
        json.dump(safe_stats, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Statistics saved: {stats_path}")
    
    # Show samples
    print(f"\n📋 SAMPLE ENTRIES:")
    sample_df = df.head(3)
    for i, (_, row) in enumerate(sample_df.iterrows()):
        print(f"   {i+1}. {row['gayo_word']}")
        if 'pos_tag' in df.columns and pd.notna(row.get('pos_tag')):
            print(f"      📍 POS: {row['pos_tag']}")
        if 'indonesian_meaning' in df.columns and pd.notna(row.get('indonesian_meaning')):
            print(f"      🇮🇩 Meaning: {row['indonesian_meaning']}")
        if 'example_count' in df.columns:
            print(f"      💬 Examples: {row['example_count']}")
        print()

if __name__ == "__main__":
    main()