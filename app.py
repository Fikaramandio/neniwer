import gradio as gr
import requests
import os

# Supabase configuration
SUPABASE_URL = "https://reiayveqbmlvnsfkxcal.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJlaWF5dmVxYm1sdm5zZmt4Y2FsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE4ODc0MjYsImV4cCI6MjA3NzQ2MzQyNn0.HYRXvPcX5Ttn18wuYpfSLoVBUoM6-2y1V1w3iBuUhVw"

def search_gayo(query):
    if not query or len(query) < 2:
        return "Masukkan minimal 2 karakter"
    
    try:
        headers = {
            "apikey": SUPABASE_KEY,
            "Authorization": f"Bearer {SUPABASE_KEY}"
        }
        
        url = f"{SUPABASE_URL}/rest/v1/gayo_knowledge_base"
        params = {
            "or": f"(gayo_word.ilike.%{query}%,indonesian_meaning.ilike.%{query}%)",
            "limit": 6
        }
        
        response = requests.get(url, headers=headers, params=params)
        
        if response.status_code == 200:
            results = response.json()
            if results:
                output = f"🔍 Ditemukan {len(results)} hasil:\n\n"
                for i, item in enumerate(results, 1):
                    output += f"{i}. **{item.get('gayo_word', 'N/A')}** - {item.get('indonesian_meaning', 'N/A')}\n"
                    if item.get('cultural_context'):
                        output += f"   🏛️ {item['cultural_context'][:100]}...\n"
                    output += "\n"
                return output
            else:
                return "❌ Tidak ditemukan hasil"
        else:
            return "❌ Error mengakses database"
            
    except Exception as e:
        return f"❌ Error: {str(e)}"

# Simple interface
iface = gr.Interface(
    fn=search_gayo,
    inputs=gr.Textbox(label="Cari kata dalam Bahasa Gayo", placeholder="contoh: makan, rumah..."),
    outputs=gr.Markdown(label="Hasil Pencarian"),
    title="🤖 AI Assistant Bahasa Gayo",
    description="Cari pengetahuan bahasa dan budaya Gayo Bener Meriah (968 entri)"
)

if __name__ == "__main__":
    iface.launch()