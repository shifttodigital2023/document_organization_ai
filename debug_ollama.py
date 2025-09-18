#!/usr/bin/env python3
"""
Debug script to troubleshoot Ollama model detection
"""
import ollama
import json

def debug_ollama():
    print("🔍 Debugging Ollama Model Detection")
    print("=" * 50)
    
    try:
        print("1. Testing ollama.list()...")
        models_response = ollama.list()
        print(f"   Response type: {type(models_response)}")
        print(f"   Response content:")
        print(json.dumps(models_response, indent=2))
        print()
        
        # Process the response like our health check does
        print("2. Processing response...")
        
        if isinstance(models_response, dict) and 'models' in models_response:
            models_list = models_response['models']
            print(f"   Found 'models' key with {len(models_list)} items")
        elif isinstance(models_response, list):
            models_list = models_response
            print(f"   Response is direct list with {len(models_list)} items")
        else:
            models_list = []
            print("   No recognizable structure, using empty list")
        
        print("\n3. Extracting model names...")
        available_models = []
        for i, model in enumerate(models_list):
            print(f"   Model {i}: {model} (type: {type(model)})")
            if isinstance(model, dict):
                name = model.get('name') or model.get('model') or model.get('id')
                if name:
                    available_models.append(name)
                    print(f"     → Extracted name: '{name}'")
                else:
                    print(f"     → No name found in keys: {list(model.keys())}")
            elif isinstance(model, str):
                available_models.append(model)
                print(f"     → Direct string: '{model}'")
        
        print(f"\n4. Final available models: {available_models}")
        
        # Test matching
        target_model = "llama2"
        print(f"\n5. Testing matches for '{target_model}':")
        
        model_found = False
        for available_model in available_models:
            exact_match = available_model == target_model
            starts_with = available_model.startswith(f"{target_model}:")
            ends_with = available_model.endswith(f":{target_model}")
            
            print(f"   '{available_model}':")
            print(f"     - Exact match: {exact_match}")
            print(f"     - Starts with '{target_model}:': {starts_with}")
            print(f"     - Ends with ':{target_model}': {ends_with}")
            
            if exact_match or starts_with or ends_with:
                model_found = True
                print(f"     ✅ MATCH FOUND!")
            else:
                print(f"     ❌ No match")
        
        print(f"\n6. Final result: Model '{target_model}' found = {model_found}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_ollama()
