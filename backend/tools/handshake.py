import urllib.request
import json
import time

OLLAMA_HOST = "http://localhost:11434"
MODEL = "llama3.2:latest"

def check_connection():
    print(f"[INFO] Connecting to {OLLAMA_HOST}...")
    try:
        with urllib.request.urlopen(f"{OLLAMA_HOST}/api/tags") as response:
            if response.status != 200:
                print(f"[ERROR] Server returned status {response.status}")
                return False
            data = json.loads(response.read().decode())
            models = [m['name'] for m in data.get('models', [])]
            print(f"[SUCCESS] Connection Open. Available models: {models}")
            
            if any("llama3.2" in m for m in models):
                print(f"[SUCCESS] Model '{MODEL}' found!")
                return True
            else:
                print(f"[WARN] Model '{MODEL}' NOT found.")
                print(f"[INFO] Attempting to pull '{MODEL}' via API...")
                pull_model(MODEL)
                return True 
    except Exception as e:
        print(f"[ERROR] Connection Failed: {e}")
        return False

def pull_model(model_name):
    url = f"{OLLAMA_HOST}/api/pull"
    data = json.dumps({"name": model_name}).encode('utf-8')
    req = urllib.request.Request(url, data=data, method="POST")
    try:
        print(f"[INFO] Requesting pull for {model_name}...")
        with urllib.request.urlopen(req) as response:
            print("[INFO] Pull started. Response received.")
    except Exception as e:
        print(f"[ERROR] Pull Failed: {e}")

def test_generation():
    print(f"\n[TEST] Testing Generation with {MODEL}...")
    url = f"{OLLAMA_HOST}/api/generate"
    data = json.dumps({
        "model": MODEL, 
        "prompt": "Are you ready? Reply 'Yes'.", 
        "stream": False
    }).encode('utf-8')
    
    req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(f"[AI REPLY] {result.get('response', '').strip()}")
            print("[SUCCESS] Handshake Success!")
    except Exception as e:
        print(f"[ERROR] Generation Failed: {e}")
        print("[INFO] NOTE: If the model is currently pulling, this failure is expected. Wait for pull to complete.")

if __name__ == "__main__":
    if check_connection():
        test_generation()
