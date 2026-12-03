import re
NEGATION_WORDS = {
    "not", "no", "never", "without", "cannot",
    "don't", "doesn't", "isn't", "can't", "won't",
    "disable", "block","off"
}




def get_numbers(text):
    text = text.replace(",", "")                  # 50,000 -> 50000
    return set(re.findall(r"\d+(?:\.\d+)?", text))


def get_words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def why_blocked(a, b):
    """Return the reason a cache hit should be refused, or "" if it looks safe."""
    if get_numbers(a) != get_numbers(b):
        return "numbers differ"

    words_a, words_b = get_words(a), get_words(b)

    if bool(set(words_a) & NEGATION_WORDS) != bool(set(words_b) & NEGATION_WORDS):
        return "negation differs"

    if words_a != words_b and sorted(words_a) == sorted(words_b):
        return "same words, different order"

    return ""


def safe_to_reuse(a, b):
    return why_blocked(a, b) == ""