from collections import defaultdict, Counter
import re

def load_corpus(path="data/corpus.txt"):
    """Charge et tokenise le corpus."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().lower()
    # Tokenisation simple
    words = re.findall(r'\b[a-zàâäéèêëîïôùûüÿç~]+\b', text)
    return words

def build_bigram_model(words: list) -> dict:
    """Construit un modèle de bigrammes."""
    bigrams = defaultdict(Counter)
    for i in range(len(words) - 1):
        bigrams[words[i]][words[i+1]] += 1
    return bigrams

# Chargement au démarrage
print("Chargement du corpus pour les suggestions...")
WORDS = load_corpus()
BIGRAM_MODEL = build_bigram_model(WORDS)
print(f"✅ Modèle de bigrammes prêt ({len(BIGRAM_MODEL)} mots)")

def suggest_next_words(word: str, max_suggestions: int = 3) -> list:
    """Suggère les mots suivants les plus probables."""
    word = word.lower()
    if word not in BIGRAM_MODEL:
        return []
    most_common = BIGRAM_MODEL[word].most_common(max_suggestions)
    return [w for w, count in most_common]