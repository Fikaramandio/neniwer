import json
import pandas as pd
from pathlib import Path
import random

class GayoNativeValidator:
    def __init__(self, data_dir="data/full_book"):
        self.data_dir = Path(data_dir)
        self.load_data()
        
    def load_data(self):
        """Load extracted data untuk validation"""
        print("📂 Loading extracted data for native speaker validation...")
        
        # Load vocabulary
        vocab_path = self.data_dir / "vocabulary_entries.csv"
        if vocab_path.exists():
            self.vocabulary = pd.read_csv(vocab_path)
            print(f"   📚 Vocabulary: {len(self.vocabulary)} entries")
        else:
            self.vocabulary = pd.DataFrame()
            print("   ❌ Vocabulary file not found")
        
        # Load examples
        examples_path = self.data_dir / "interlinear_examples.csv" 
        if examples_path.exists():
            self.examples = pd.read_csv(examples_path)
            print(f"   📖 Examples: {len(self.examples)} items")
        else:
            self.examples = pd.DataFrame()
            print("   ❌ Examples file not found")
            
        # Load grammar rules
        grammar_path = self.data_dir / "grammar_rules.csv"
        if grammar_path.exists():
            self.grammar_rules = pd.read_csv(grammar_path)
            print(f"   📝 Grammar rules: {len(self.grammar_rules)} items")
        else:
            self.grammar_rules = pd.DataFrame()
            print("   ❌ Grammar rules file not found")
    
    def show_validation_samples(self, sample_size=10):
        """Show random samples untuk validation oleh native speaker"""
        print(f"\n🔍 Showing {sample_size} random samples for validation:")
        print("="*60)
        
        # Sample vocabulary
        if len(self.vocabulary) > 0:
            print("\n📚 VOCABULARY SAMPLES:")
            vocab_samples = self.vocabulary.sample(min(sample_size, len(self.vocabulary)))
            for i, (_, row) in enumerate(vocab_samples.iterrows(), 1):
                print(f"   {i}. {row['gayo_word']} → \"{row['translation']}\"")
                if pd.notna(row.get('gloss')) and row['gloss']:
                    print(f"      Gloss: {row['gloss']}")
                print(f"      Page: {row['source_page']}")
        
        # Sample examples
        if len(self.examples) > 0:
            print("\n📖 INTERLINEAR EXAMPLES:")
            example_samples = self.examples.sample(min(sample_size, len(self.examples)))
            for i, (_, row) in enumerate(example_samples.iterrows(), 1):
                print(f"   {i}. Gayo: {row['gayo_text']}")
                if pd.notna(row.get('gloss')) and row['gloss']:
                    print(f"      Gloss: {row['gloss']}")
                print(f"      Translation: {row['translation']}")
                print(f"      Page: {row['source_page']}")
        
        # Sample grammar rules
        if len(self.grammar_rules) > 0:
            print("\n📝 GRAMMAR RULES:")
            grammar_samples = self.grammar_rules.sample(min(5, len(self.grammar_rules)))
            for i, (_, row) in enumerate(grammar_samples.iterrows(), 1):
                print(f"   {i}. {row['rule_text'][:100]}...")
                print(f"      Page: {row['source_page']}")
    
    def enhance_cultural_context(self):
        """Native speaker dapat menambahkan cultural context"""
        print("\n🏛️ CULTURAL CONTEXT ENHANCEMENT OPPORTUNITIES:")
        print("="*60)
        
        cultural_enhancements = [
            "Add cultural usage notes untuk vocabulary",
            "Annotate examples dengan social context", 
            "Identify traditional concepts & terms",
            "Add regional dialect variations",
            "Note ceremonial/ritual language",
            "Identify kinship terms & relationships",
            "Add proverbs & traditional wisdom"
        ]
        
        for i, enhancement in enumerate(cultural_enhancements, 1):
            print(f"   {i}. {enhancement}")
    
    def create_validation_checklist(self):
        """Buat checklist untuk native speaker validation"""
        print("\n✅ NATIVE SPEAKER VALIDATION CHECKLIST:")
        print("="*60)
        
        checklist = {
            "vocabulary_validation": [
                "Check translation accuracy",
                "Verify word usage context", 
                "Identify missing common words",
                "Note regional variations",
                "Flag potential misinterpretations"
            ],
            "example_validation": [
                "Verify sentence naturalness",
                "Check cultural appropriateness",
                "Validate translation accuracy",
                "Note context usage",
                "Identify better examples"
            ],
            "grammar_validation": [
                "Verify rule explanations",
                "Check example relevance",
                "Note missing patterns",
                "Validate linguistic accuracy"
            ],
            "cultural_enhancement": [
                "Add cultural annotations",
                "Note traditional contexts", 
                "Identify sensitive terms",
                "Add usage restrictions"
            ]
        }
        
        for category, items in checklist.items():
            print(f"\n📋 {category.upper().replace('_', ' ')}:")
            for item in items:
                print(f"   ☐ {item}")
    
    def generate_validation_report(self):
        """Generate validation report template"""
        report = {
            "validation_summary": {
                "total_vocabulary": len(self.vocabulary),
                "total_examples": len(self.examples),
                "total_grammar_rules": len(self.grammar_rules),
                "validation_status": "PENDING_NATIVE_SPEAKER",
                "estimated_validation_time": "2-4 hours"
            },
            "quality_metrics": {
                "expected_accuracy": "85-95% (native speaker estimate)",
                "cultural_relevance": "To be assessed",
                "completeness": "To be assessed", 
                "practical_utility": "To be assessed"
            },
            "enhancement_opportunities": [
                "Add cultural context annotations",
                "Include regional dialect notes",
                "Enhance dengan everyday usage examples",
                "Add traditional knowledge references"
            ]
        }
        
        # Save report
        report_path = self.data_dir / "native_validation_report.json"
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print(f"\n💾 Validation report saved: {report_path}")
        return report

def main():
    """Main validation interface untuk native speaker"""
    print("🎯 GAYO NATIVE SPEAKER VALIDATION INTERFACE")
    print("="*60)
    
    validator = GayoNativeValidator()
    
    # Show data summary
    print(f"\n📊 DATA SUMMARY FOR VALIDATION:")
    print(f"   📚 Vocabulary entries: {len(validator.vocabulary)}")
    print(f"   📖 Interlinear examples: {len(validator.examples)}") 
    print(f"   📝 Grammar rules: {len(validator.grammar_rules)}")
    
    # Show samples untuk validation
    validator.show_validation_samples(sample_size=8)
    
    # Show enhancement opportunities
    validator.enhance_cultural_context()
    
    # Show validation checklist
    validator.create_validation_checklist()
    
    # Generate report
    report = validator.generate_validation_report()
    
    print("\n" + "="*60)
    print("🎉 READY FOR NATIVE SPEAKER VALIDATION!")
    print("="*60)
    print("💡 Next steps sebagai native speaker:")
    print("   1. Review the samples above")
    print("   2. Use the checklist sebagai guide") 
    print("   3. Note corrections & enhancements")
    print("   4. Add cultural context insights")
    print("   5. Validate untuk AI training readiness")
    print("="*60)

if __name__ == "__main__":
    main()