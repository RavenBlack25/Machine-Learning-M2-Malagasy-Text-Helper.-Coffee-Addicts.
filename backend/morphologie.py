import morfessor
import re

# Préfixes et suffixes connus du malgache
PREFIXES = [
    "mi", "ma", "maha", "man", "voa", "tsy", "faha",
    "mp", "mpi", "mpan", "an", "ka", "fi", "ha"
]

SUFFIXES = [
    "ana", "ina", "iko", "nao", "ny", "ko", "ntsika",
    "nareo", "izy", "na", "va"
]

def load_morfessor_model(corpus_path="data/corpus.txt"):
    """Entraîne un modèle Morfessor sur le corpus."""
    print("Entraînement du modèle Morfessor...")
    io = morfessor.MorfessorIO()

    with open(corpus_path, "r", encoding="utf-8") as f:
        text = f.read().lower()

    words = re.findall(r'\b[a-zàâäéèêëîïôùûüÿç~]+\b', text)
    word_counts = {}
    for w in words:
        word_counts[w] = word_counts.get(w, 0) + 1

    train_data = [(count, word) for word, count in word_counts.items()]

    model = morfessor.BaselineModel()
    model.train_online(iter(train_data))
    print("✅ Modèle Morfessor prêt")
    return model

MORFESSOR_MODEL = load_morfessor_model()

def get_root(word: str) -> dict:
    """Retourne la racine et les morphèmes d'un mot."""
    word = word.lower()

    # Segmentation par Morfessor
    segments, _ = MORFESSOR_MODEL.viterbi_segment(word)

    # Détection des préfixes connus
    detected_prefix = None
    for prefix in PREFIXES:
        if word.startswith(prefix) and len(word) > len(prefix) + 2:
            detected_prefix = prefix
            break

    # Détection des suffixes connus
    detected_suffix = None
    for suffix in SUFFIXES:
        if word.endswith(suffix) and len(word) > len(suffix) + 2:
            detected_suffix = suffix
            break

    # Racine = mot sans préfixe et suffixe connus
    root = word
    if detected_prefix:
        root = root[len(detected_prefix):]
    if detected_suffix:
        root = root[:-len(detected_suffix)]

    return {
        "mot": word,
        "segments_morfessor": segments,
        "prefixe": detected_prefix,
        "suffixe": detected_suffix,
        "racine": root if root else word
    }