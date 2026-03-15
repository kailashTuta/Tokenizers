from transformers import AutoTokenizer

# A list of colors in RGB for representing the tokens
DEFAULT_COLORS = [
    '102;194;165', '252;141;98', '141;160;203',
    '231;138;195', '166;216;84', '255;217;47'
]

def show_tokens(sentence: str, tokenizer_name: str, colors=None):
    """Show the tokens each separated by a different color."""
    if colors is None:
        colors = DEFAULT_COLORS

    tokenizer = AutoTokenizer.from_pretrained(tokenizer_name)
    token_ids = tokenizer(sentence).input_ids

    print(f"\n--- {tokenizer_name} ---")
    print(f"Vocab length: {len(tokenizer)}")

    for idx, token_id in enumerate(token_ids):
        token_text = tokenizer.decode(token_id)
        print(
            f"\x1b[0;30;48;2;{colors[idx % len(colors)]}m" +
            token_text +
            "\x1b[0m",
            end=' '
        )
    print("\n")
