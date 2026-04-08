from models import Livre, Utilisateur


class Bibliotheque:
    def __init__(self, livres: list[Livre] | None = None, utilisateurs: list[Utilisateur] | None = None):
        self.livres = livres if livres is not None else []
        self.utilisateurs = utilisateurs if utilisateurs is not None else []

    def ajouter_livre(self, titre: str, auteur: str) -> str:
        if self._trouver_livre(titre):
            return "Ce livre existe deja."
        self.livres.append(Livre(titre, auteur))
        return "Livre ajoute avec succes."

    def supprimer_livre(self, titre: str) -> str:
        livre = self._trouver_livre(titre)
        if not livre:
            return "Livre introuvable."
        if not livre.disponible:
            return "Impossible de supprimer: livre actuellement emprunte."
        self.livres.remove(livre)
        return "Livre supprime avec succes."

    def afficher_livres(self) -> str:
        if not self.livres:
            return "Aucun livre dans la bibliotheque."
        lignes = []
        for i, livre in enumerate(self.livres, start=1):
            etat = "Disponible" if livre.disponible else f"Emprunte par {livre.emprunte_par}"
            lignes.append(f"{i}. {livre.titre} - {livre.auteur} [{etat}]")
        return "\n".join(lignes)

    def rechercher_livre(self, mot_cle: str) -> str:
        mot_cle = mot_cle.lower().strip()
        resultats = [
            livre
            for livre in self.livres
            if mot_cle in livre.titre.lower() or mot_cle in livre.auteur.lower()
        ]
        if not resultats:
            return "Aucun resultat."
        lignes = []
        for i, livre in enumerate(resultats, start=1):
            etat = "Disponible" if livre.disponible else f"Emprunte par {livre.emprunte_par}"
            lignes.append(f"{i}. {livre.titre} - {livre.auteur} [{etat}]")
        return "\n".join(lignes)

    def ajouter_utilisateur(self, nom: str) -> str:
        if self._trouver_utilisateur(nom):
            return "Cet utilisateur existe deja."
        self.utilisateurs.append(Utilisateur(nom))
        return "Utilisateur ajoute avec succes."

    def afficher_utilisateurs(self) -> str:
        if not self.utilisateurs:
            return "Aucun utilisateur enregistre."
        return "\n".join(f"{i}. {u.nom}" for i, u in enumerate(self.utilisateurs, start=1))

    def emprunter_livre(self, titre: str, nom_utilisateur: str) -> str:
        livre = self._trouver_livre(titre)
        if not livre:
            return "Livre introuvable."
        utilisateur = self._trouver_utilisateur(nom_utilisateur)
        if not utilisateur:
            return "Utilisateur introuvable."
        if not livre.disponible:
            return f"Livre deja emprunte par {livre.emprunte_par}."
        livre.emprunte_par = utilisateur.nom
        return "Emprunt enregistre avec succes."

    def retourner_livre(self, titre: str) -> str:
        livre = self._trouver_livre(titre)
        if not livre:
            return "Livre introuvable."
        if livre.disponible:
            return "Ce livre est deja disponible."
        livre.emprunte_par = None
        return "Retour enregistre avec succes."

    def verifier_disponibilite(self, titre: str) -> str:
        livre = self._trouver_livre(titre)
        if not livre:
            return "Livre introuvable."
        if livre.disponible:
            return f"'{livre.titre}' est disponible."
        return f"'{livre.titre}' est emprunte par {livre.emprunte_par}."

    def to_dict(self) -> dict:
        return {
            "livres": [livre.to_dict() for livre in self.livres],
            "utilisateurs": [utilisateur.to_dict() for utilisateur in self.utilisateurs],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Bibliotheque":
        livres = [Livre.from_dict(item) for item in data.get("livres", [])]
        utilisateurs = [Utilisateur.from_dict(item) for item in data.get("utilisateurs", [])]
        return cls(livres=livres, utilisateurs=utilisateurs)

    def _trouver_livre(self, titre: str) -> Livre | None:
        titre = titre.lower().strip()
        for livre in self.livres:
            if livre.titre.lower() == titre:
                return livre
        return None

    def _trouver_utilisateur(self, nom: str) -> Utilisateur | None:
        nom = nom.lower().strip()
        for utilisateur in self.utilisateurs:
            if utilisateur.nom.lower() == nom:
                return utilisateur
        return None
