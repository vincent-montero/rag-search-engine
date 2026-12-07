import string
from functools import lru_cache

from nltk.stem import PorterStemmer

from .search_utils import load_stopwords

_PUNCT_TABLE = str.maketrans("", "", string.punctuation)
_stemmer = PorterStemmer()


def _normalize(text: str) -> str:
    return text.lower().translate(_PUNCT_TABLE)


@lru_cache(maxsize=1)
def _stopwords() -> frozenset[str]:
    # Read once on first call, then served from cache
    return frozenset(_normalize(w) for w in load_stopwords())


def tokenize_text(text: str) -> list[str]:
    stopwords = _stopwords()
    return [
        _stemmer.stem(token)
        for token in _normalize(text).split()
        if token not in stopwords
    ]
