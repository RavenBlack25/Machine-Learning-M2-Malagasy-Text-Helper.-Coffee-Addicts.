import requests
import urllib3
from bs4 import BeautifulSoup
import time
import json

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://tenymalagasy.org"

def get_all_ranges():
    """Récupère tous les liens de plages depuis la page principale."""
    url = f"{BASE_URL}/bins/alphaLists?lang=mg"
    response = requests.get(url, timeout=10, verify=False)
    soup = BeautifulSoup(response.text, "html.parser")

    ranges = []
    seen = set()  # ← Ajout
    for a_tag in soup.select("a[href*='range=']"):
        href = a_tag["href"]
        if href not in seen:  # ← Ajout
            seen.add(href)    # ← Ajout
            ranges.append(href)

    print(f"✅ {len(ranges)} plages trouvées")
    return ranges

def scrape_words_by_range(href):
    """Scrape tous les mots d'une plage donnée."""
    url = f"{BASE_URL}{href}"
    try:
        response = requests.get(url, timeout=10, verify=False)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        words = []
        for row in soup.select("tr.menuLink"):
            cols = row.find_all("td")
            if len(cols) >= 1:
                a_tag = cols[0].find("a")
                if not a_tag:
                    continue
                mot = a_tag.get_text(strip=True).lower()
                anglais = cols[1].get_text(strip=True) if len(cols) > 1 else ""
                francais = cols[2].get_text(strip=True) if len(cols) > 2 else ""

                if mot:
                    words.append({
                        "mot": mot,
                        "anglais": anglais,
                        "francais": francais
                    })
        return words

    except Exception as e:
        print(f"Erreur pour '{href}': {e}")
        return []

def build_dictionary():
    """Construit le dictionnaire complet."""
    print("Récupération des plages...")
    ranges = get_all_ranges()

    all_words = []
    all_word_set = set()

    for i, href in enumerate(ranges):
        print(f"[{i+1}/{len(ranges)}] Scraping {href}")
        words = scrape_words_by_range(href)
        for w in words:
            if w["mot"] not in all_word_set:
                all_word_set.add(w["mot"])
                all_words.append(w)
        time.sleep(1)

    # Sauvegarde TXT
    with open("backend/data/dictionnaire.txt", "w", encoding="utf-8") as f:
        for w in sorted(all_word_set):
            f.write(w + "\n")

    # Sauvegarde JSON
    with open("backend/data/dictionnaire.json", "w", encoding="utf-8") as f:
        json.dump(all_words, f, ensure_ascii=False, indent=2)

    print(f"\n✅ {len(all_words)} mots sauvegardés !")
    print(f"   → backend/data/dictionnaire.txt")
    print(f"   → backend/data/dictionnaire.json")

if __name__ == "__main__":
    build_dictionary()