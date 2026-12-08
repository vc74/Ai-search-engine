STOPWORDS = frozenset("""
a an the and or but if of to in on at for from by with about as into is are was were
be been being do does did have has had i you he she it we they me my your our their
this that these those what which who whom how why when where can could should would
will shall may might must not no yes than then so such very just also more most some
any each other tell explain define please
""".split())


def extract_keywords(normalized: str, max_keywords: int = 8) -> list[str]:
    tokens = [t for t in normalized.split() if t not in STOPWORDS and len(t) > 1]
    seen: dict[str, None] = {}
    for t in tokens:
        seen.setdefault(t)
    words = list(seen)
    # add bigrams for multi-word queries ("machine learning")
    bigrams = [f"{a} {b}" for a, b in zip(tokens, tokens[1:])]
    return (words + bigrams)[:max_keywords]
