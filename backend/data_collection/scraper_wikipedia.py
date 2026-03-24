import requests
import time

API_URL = "https://mg.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_all_page_titles(limit=500):
    """Récupère les titres de toutes les pages Wikipedia malgache."""
    print("Connexion à mg.wikipedia.org...")
    titles = []
    params = {
        "action": "query",
        "list": "allpages",
        "aplimit": 50,
        "format": "json"
    }

    while len(titles) < limit:
        print(f"  Récupération titres... ({len(titles)}/{limit})")
        r = requests.get(API_URL, params=params, timeout=10, headers=HEADERS)
        print(f"  Status: {r.status_code}")
        response = r.json()
        pages = response["query"]["allpages"]
        titles += [p["title"] for p in pages]

        if "continue" in response:
            params["apcontinue"] = response["continue"]["apcontinue"]
        else:
            break

        time.sleep(1)

    print(f"✅ {len(titles)} titres récupérés")
    return titles[:limit]

def get_page_text(title):
    """Récupère le texte brut d'une page Wikipedia."""
    params = {
        "action": "query",
        "titles": title,
        "prop": "extracts",
        "explaintext": True,
        "format": "json"
    }
    response = requests.get(API_URL, params=params, timeout=10, headers=HEADERS).json()
    pages = response["query"]["pages"]
    page = next(iter(pages.values()))
    return page.get("extract", "")

def build_corpus(limit=2000):
    """Construit le corpus à partir de Wikipedia malgache."""
    titles = get_all_page_titles(limit)

    corpus = []
    for i, title in enumerate(titles):
        print(f"[{i+1}/{len(titles)}] {title}")
        text = get_page_text(title)

        # Filtre : texte suffisamment long et en malgache
        if text and len(text) > 200:
            # Exclure les astéroïdes et titres entre parenthèses
            if not title.strip().startswith("("):
                corpus.append(text)

    with open("backend/data/corpus.txt", "w", encoding="utf-8") as f:
        f.write("\n\n".join(corpus))

    print(f"\n✅ Corpus sauvegardé : {len(corpus)} articles utiles.")
    print(f"   → backend/data/corpus.txt")

if __name__ == "__main__":
    build_corpus()