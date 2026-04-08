class Livre:
    def __init__(self, titre: str, auteur: str, emprunte_par: str | None = None):
        self.titre = titre.strip()
        self.auteur = auteur.strip()
        self.emprunte_par = emprunte_par

    @property
    def disponible(self) -> bool:
        return self.emprunte_par is None

    def to_dict(self) -> dict:
        return {
            "titre": self.titre,
            "auteur": self.auteur,
            "emprunte_par": self.emprunte_par,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Livre":
        return cls(
            titre=data.get("titre", ""),
            auteur=data.get("auteur", ""),
            emprunte_par=data.get("emprunte_par"),
        )
