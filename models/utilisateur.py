class Utilisateur:
    def __init__(self, nom: str):
        self.nom = nom.strip()

    def to_dict(self) -> dict:
        return {"nom": self.nom}

    @classmethod
    def from_dict(cls, data: dict) -> "Utilisateur":
        return cls(nom=data.get("nom", ""))
