import warnings

from config import DEFAULT_TEXT, MODEL_NAMES
from tokenizer_utils import show_tokens

warnings.filterwarnings('ignore')


def main() -> None:
    for model in MODEL_NAMES:
        show_tokens(DEFAULT_TEXT, model)


if __name__ == '__main__':
    main()
