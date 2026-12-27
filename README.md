# Capstone SaaS Builder: Idea to Three Starter Files

A small Python capstone that turns a one sentence SaaS idea into three starter files through one LLM JSON response: a landing page, a backend stub, and a marketing document.

Full write-up: https://muhammadrauf.com/ai-saas-builder-python/

## Scope, read first

This is a three file starter generator, not an autonomous full stack builder. It does not create authentication, a database, billing, a dashboard, deployment, or tests for the generated app, and it never runs or verifies the generated server. If the OpenAI package is missing, or the API key is missing, it writes mock or placeholder files and still reports success with exit status zero. Read the output before trusting a run.

## Features

- One prompt asking for exactly three JSON keys: index.html, server.py, marketing.md
- JSON object response format, parsed and written to an output folder
- Filename flattening that contains classic path traversal strings inside output
- Command line idea input with argparse

## Installation

```bash
git clone https://github.com/muhammadrauf786/Capstone-Autonomous-Full-Stack-SaaS-Builder.git
cd Capstone-Autonomous-Full-Stack-SaaS-Builder
pip install -r requirements.txt
python src/saas_builder.py --idea "A CRM specifically designed for dog walkers."
```

Set OPENAI_API_KEY in your environment for a real generation. Python 3.9 or newer. The generated files land in output/ and overwrite previous files with the same names. Treat generated code as untrusted and review it before running.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed on 2026-12-27. It checks only that the module loads and the generator function exists. Filename handling, JSON validation, mock behaviour, and overwriting are not covered. The command line was also run without the OpenAI package or key, which wrote mock files and exited zero.

## Limitations

- Silent mock success: missing package or missing key still prints a completion banner
- Exactly three keys is requested in the prompt but never validated; extra files are written
- File content types are not checked, so non text values can crash the writer mid run
- Filename flattening loses folder structure, duplicate basenames overwrite each other, and dot or double dot names crash the writer
- Hidden files and script files are allowed; there is no extension allow list or size limit
- Existing output files are overwritten with no prompt, backup, or diff
- Output capped at 1500 tokens for all three files, so larger ideas can truncate the JSON
- Hardcoded older model, unpinned openai dependency, mixed old and new client setup, no timeout or retry
- Generated server is never imported, tested, or previewed; no generated requirements file

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Loud failure instead of mock success, schema validation, and filename tests are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related LLM and AI automation work: https://muhammadrauf.com/ai-solutions/
