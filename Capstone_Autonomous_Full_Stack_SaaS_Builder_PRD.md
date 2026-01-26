# Product Requirements Document (PRD)

**Project Title:** Capstone: Auto SaaS Builder
**Category:** Python - AI Agents & Orchestration
**Target Audience:** Founders, Indie Hackers, Automators.

## 1. Executive Summary & Objective
The Month 11 Capstone project is the culmination of our orchestration efforts. The "Auto SaaS Builder" takes a high-level SaaS idea (e.g., "A CRM for pet sitters") and autonomously generates the boilerplate scaffolding for it. It creates the HTML landing page, the backend server script stub, and a marketing copy file all at once.

## 2. Core Features & Capabilities
- **Multi-File Generation:** Uses the LLM to output file contents for multiple parts of a web app.
- **Agentic Scaffolding:** Automatically writes the generated code to disk into an output directory.
- **Prompt Engineering:** Enforces a structured JSON output from the LLM to ensure parseability of the different file components.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`, `os`

### 3.1 Required Directory Structure
```text
Capstone_Autonomous_Full_Stack_SaaS_Builder/
├── Capstone_Autonomous_Full_Stack_SaaS_Builder_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── saas_builder.py
└── tests/
    └── test_saas_builder.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Solopreneur / Automation Toolkit.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Capstone Auto SaaS Builder`.
  - **Commit 2:** Message: `Add strict JSON parsing logic for LLM output`.
  - **Commit 3:** Message: `Implement file-writing scaffolding engine`.

## 5. Security & Edge Cases
- **Malicious Path Traversal:** The LLM might try to output files like `../../etc/passwd`. The script MUST sanitize all filenames and strictly write only to a designated `output/` directory inside the project workspace.
