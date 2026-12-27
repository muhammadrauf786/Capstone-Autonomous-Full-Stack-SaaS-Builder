# Contributing

Thanks for your interest in Capstone SaaS Builder.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for generation, validation, or file writing changes.
- Missing package, missing key, and invalid model output must fail loudly with a non-zero exit, never mock success.
- Add tests for traversal names, duplicate basenames, dot segments, extra keys, and non text content.
- Never commit a real API key or generated output with secrets.
