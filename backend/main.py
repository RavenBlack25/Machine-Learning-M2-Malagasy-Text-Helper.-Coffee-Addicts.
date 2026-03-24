from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from correction import check_text, is_correct, suggest_corrections
from suggestion import suggest_next_words
from morphologie import get_root

app = FastAPI(title="API Editeur Malgache")

# Middleware CORS — doit être avant les routes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modèles de requêtes
class TextRequest(BaseModel):
    text: str

class WordRequest(BaseModel):
    word: str

# ─── ENDPOINTS ───────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "API Editeur Malgache opérationnelle"}

@app.post("/api/check")
def check(req: TextRequest):
    """Vérifie l'orthographe d'un texte entier."""
    errors = check_text(req.text)
    return {
        "text": req.text,
        "errors": errors
    }

@app.post("/api/suggest")
def suggest(req: WordRequest):
    """Suggère les mots suivants les plus probables."""
    suggestions = suggest_next_words(req.word)
    return {
        "word": req.word,
        "suggestions": suggestions
    }

@app.post("/api/root")
def root_word(req: WordRequest):
    """Retourne la racine morphologique d'un mot."""
    result = get_root(req.word)
    return result