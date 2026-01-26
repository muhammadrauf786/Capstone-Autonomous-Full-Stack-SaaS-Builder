import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def generate_saas_scaffolding(idea: str) -> dict:
    if not openai:
        return {
            "index.html": "<html><body><h1>Mock SaaS</h1></body></html>",
            "server.py": "# Mock server\nprint('Running server')",
            "marketing.md": "# Mock Marketing\nBuy this SaaS."
        }
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {
            "index.html": "<html><body><h1>Missing API Key</h1></body></html>",
            "server.py": "# Missing API Key",
            "marketing.md": "# Missing API Key"
        }

    openai.api_key = api_key
    
    sys_prompt = """You are an elite Autonomous SaaS Builder.
The user will provide a one-sentence idea for a SaaS application.
You must generate the boilerplate scaffolding for it.
Your output MUST be a valid JSON object containing exactly three keys:
- "index.html" : A beautiful landing page for the SaaS.
- "server.py" : A FastAPI or Flask stub for the backend.
- "marketing.md" : A short marketing copy document.
Do not output anything outside of the JSON object. Do not use markdown code blocks around the JSON.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": f"Idea: {idea}"}
            ],
            max_tokens=1500,
            response_format={ "type": "json_object" }
        )
        response_text = completion.choices[0].message.content.strip()
        return json.loads(response_text)
    except Exception as e:
        print(f"Error generating SaaS scaffolding: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Auto SaaS Builder")
    parser.add_argument("--idea", type=str, required=True, help="One-sentence description of the SaaS idea")
    args = parser.parse_args()

    print(f"[*] Analyzing SaaS Idea: '{args.idea}'")
    print("[*] Engaging Autonomous Architect Agent to build scaffolding...\n")
    
    files = generate_saas_scaffolding(args.idea)
    
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../output'))
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    for filename, content in files.items():
        # Strict validation to prevent path traversal
        safe_filename = os.path.basename(filename)
        if not safe_filename:
            continue
            
        filepath = os.path.join(output_dir, safe_filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"[+] Successfully wrote {safe_filename}")

    print("\n==================================================")
    print(f"SaaS Scaffolding complete! Check the '{output_dir}' directory.")
    print("==================================================")

if __name__ == "__main__":
    main()
