
"""
Layer 3: Tool
Goal: Generate test cases using Ollama (CLI Mode / Service Mode).
This script captures the deterministic logic for calling the LLM.
"""
import sys
import json
import urllib.request

OLLAMA_API = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

DEFAULT_TEMPLATE = """
Role: Senior BDD Automation Engineer.
Task: Generate high-quality Gherkin scenarios (Given, When, Then) for the provided requirement.
Rules:
1. Use standard Gherkin syntax.
2. Structure: Feature, Scenario, and Steps (Given, When, Then, And).
3. Ensure scenarios cover Happy Path, Edge Cases, and Negative Behaviors.
4. Output ONLY the Gherkin feature file content.
5. DO NOT generate code or automation scripts.
"""

def generate_tests(code_input, template=DEFAULT_TEMPLATE, stream=True):
    prompt = f"{template}\n\nCode to Test:\n{code_input}"
    
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": stream
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(OLLAMA_API, data=data, method="POST")
    req.add_header('Content-Type', 'application/json')
    
    try:
        with urllib.request.urlopen(req) as response:
            if stream:
                # Streaming mode: We yield chunks
                for line in response:
                    if line:
                        yield json.loads(line)
            else:
                # Non-streaming
                return json.loads(response.read().decode())
    except Exception as e:
        yield {"error": str(e)}

if __name__ == "__main__":
    # Testable CLI entry point
    if len(sys.argv) > 1:
        # Read from file or arg
        input_data = sys.argv[1]
    else:
        input_data = "def add(a, b): return a + b"
        
    print(f"Generating tests for: {input_data}...")
    for chunk in generate_tests(input_data):
        if 'response' in chunk:
            print(chunk['response'], end='', flush=True)
    print("\nDone.")
