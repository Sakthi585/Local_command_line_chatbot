print("--- LOADING MODEL_LOADER.PY ---") 
import sys
from transformers import AutoModelForCausalLM, AutoTokenizer

def load_model_and_tokenizer(model_name="microsoft/DialoGPT-small"):
    
    print(f"Loading model and tokenizer for '{model_name}'...")
    print("This may take a moment on the first run as the model is downloaded.")
    
    try:
        # Load tokenizer
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        
        # Load model
        model = AutoModelForCausalLM.from_pretrained(model_name)
        
        print("Model and tokenizer loaded successfully.")
        return model, tokenizer

    except Exception as e:
        print(f"Error loading model or tokenizer: {e}", file=sys.stderr)
        print("Please check your internet connection and the model name.", file=sys.stderr)
        sys.exit(1)

