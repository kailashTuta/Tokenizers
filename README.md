# Tokenization Demo (Transformers Token Visualization)

A small Python project that demonstrates tokenization differences across models using Hugging Face tokenizers.

## Project Structure

- `src/main.py` - Entry point that loads configuration and prints tokens for each model.
- `src/config.py` - Default text and model list configuration.
- `src/tokenizer_utils.py` - Tokenization helper that prints token colors and vocabulary details.

## Prerequisites

- Python 3.10+ (or Python 3.9+ if compatible with installed transformers)
- `pip` installed

## Setup

1. Create and activate a virtual environment (recommended):
   ```bash
   cd /home/kailash/Documents/Tokenization
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install transformers
   ```

## Run

From project root:

```bash
python src/main.py
```

You should see tokenized output for each model in `MODEL_NAMES` with colored tokens.

## Customize

- Edit `src/config.py` to change `DEFAULT_TEXT` or the model names.
- Add your own model names from Hugging Face to `MODEL_NAMES`.

## Notes

- Tokenization uses `transformers.AutoTokenizer.from_pretrained(...)`, so internet access is required for first-run downloads.
- Some models may not support the same tokenizer interface; if one fails, remove or replace it.