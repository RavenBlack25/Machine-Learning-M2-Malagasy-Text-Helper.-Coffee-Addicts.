import json
from Levenshtein import distance as levenshtein_distance

# Chargement du dictionnaire
def load_dictionary(path="data/dictionnaire.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return set(word.strip().lower() for word in f.readlines())

DICTIONARY = load_dictionary()

def is_correct(word: str) -> bool:
    """Vérifie si un mot est dans le dictionnaire."""
    return word.lower() in DICTIONARY

def suggest_corrections(word: str, max_suggestions: int = 5) -> list:
    """Suggère des corrections pour un mot mal orthographié."""
    word = word.lower()

    if is_correct(word):
        return []

    # Calcule la distance de Levenshtein avec tous les mots du dictionnaire
    suggestions = []
    for dict_word in DICTIONARY:
        dist = levenshtein_distance(word, dict_word)
        if dist <= 2:  # Seulement les mots proches
            suggestions.append((dict_word, dist))

    # Trie par distance et retourne les meilleurs
    suggestions.sort(key=lambda x: x[1])
    return [w for w, d in suggestions[:max_suggestions]]

def check_text(text: str) -> dict:
    """Vérifie tous les mots d'un texte."""
    words = text.lower().split()
    results = {}

    for word in words:
        # Nettoie la ponctuation
        clean_word = word.strip(".,;:!?()[]\"'")
        if clean_word and not is_correct(clean_word):
            results[clean_word] = suggest_corrections(clean_word)

    return results