import json
from pathlib import Path

from bibliotheque import Bibliotheque


class StockageJSON:
    def __init__(self, chemin_fichier: str = "bibliotheque.json"):
        self.chemin = Path(chemin_fichier)

    def charger(self) -> Bibliotheque:
        if not self.chemin.exists():
            return Bibliotheque()
        try:
            with self.chemin.open("r", encoding="utf-8") as f:
                data = json.load(f)
            return Bibliotheque.from_dict(data)
        except (json.JSONDecodeError, OSError):
            return Bibliotheque()

    def sauvegarder(self, bibliotheque: Bibliotheque) -> None:
        with self.chemin.open("w", encoding="utf-8") as f:
            json.dump(bibliotheque.to_dict(), f, ensure_ascii=False, indent=2)
