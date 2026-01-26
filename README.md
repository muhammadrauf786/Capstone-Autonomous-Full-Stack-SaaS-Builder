# Capstone: Auto SaaS Builder

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This is the Month 11 Capstone project! The Auto SaaS Builder takes a simple one-sentence idea for a SaaS application and autonomously generates a boilerplate codebase for it. It writes an HTML landing page, a Python backend stub, and a marketing copy document, saving them safely to an output directory.

## Features
- **Multi-File Generation:** Prompts the LLM to return a strict JSON payload containing multiple files.
- **Agentic Scaffolding:** Safely writes the generated code to disk.
- **Path Traversal Protection:** Ensures the agent cannot overwrite system files outside the designated output folder.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Provide an idea to generate your SaaS scaffolding:
```bash
python src/saas_builder.py --idea "A CRM specifically designed for dog walkers."
```
Check the `output/` folder for your generated files!
