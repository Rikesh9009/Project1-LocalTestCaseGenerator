import urllib.request
import json
import sys

MODEL = "llama3.2"
URL = "http://localhost:11434/api/pull"

def pull_model():
    print(f"[INFO] Starting download for '{MODEL}'...")
    data = json.dumps({"name": MODEL}).encode('utf-8')
    req = urllib.request.Request(URL, data=data, method="POST")
    
    try:
        with urllib.request.urlopen(req) as response:
            for line in response:
                if line:
                    decoded = line.decode('utf-8')
                    try:
                        json_data = json.loads(decoded)
                        status = json_data.get('status', '')
                        completed = json_data.get('completed', 0)
                        total = json_data.get('total', 1)
                        
                        if total > 1:
                            percent = (completed / total) * 100
                            # Print progress on same line
                            sys.stdout.write(f"\r[PULLING] {status}: {percent:.2f}%     ")
                            sys.stdout.flush()
                        else:
                            print(f"[INFO] {status}")
                            
                        if status == 'success':
                            print(f"\n[SUCCESS] Download of '{MODEL}' complete!")
                            return True
                    except:
                        pass
    except Exception as e:
        print(f"\n[ERROR] Error pulling model: {e}")
        return False

if __name__ == "__main__":
    pull_model()
