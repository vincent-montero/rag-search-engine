from .search_utils import DEFAULT_SEARCH_LIMIT, load_movies
from .text_processing import tokenize_text
from .inverted_index import InvertedIndex


def has_partial_match(query_tokens: list[str], title_tokens: list[str]) -> bool:
    return any(q in t or t in q for q in query_tokens for t in title_tokens)


def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[dict]:
    index = InvertedIndex()
    index.load()
    query_tokens = tokenize_text(query)  # once, not per movie
    results = []
    for token in query_tokens:
        match = index.get_documents(token)
        results.append(match)
        if len(results) >= limit:
            break
    # for movie in load_movies():
    #     if has_partial_match(query_tokens, tokenize_text(movie["title"])):
    #         results.append(movie)
    #         if len(results) >= limit:
    #             break
    return results
