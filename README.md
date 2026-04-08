# Gestion de Bibliotheque (Python CLI)

Application console simple pour gerer :
- les livres
- les utilisateurs
- les emprunts / retours

## Fonctionnalites

- Ajouter un livre (titre, auteur)
- Supprimer un livre
- Afficher les livres
- Rechercher un livre
- Ajouter un utilisateur
- Afficher les utilisateurs
- Emprunter un livre
- Retourner un livre
- Verifier la disponibilite d'un livre
- Sauvegarde automatique dans `bibliotheque.json`

## Structure

- `main.py` : menu et interactions utilisateur
- `bibliotheque.py` : logique metier (classe `Bibliotheque`)
- `stockage.py` : chargement/sauvegarde JSON
- `models/livre.py` : classe `Livre`
- `models/utilisateur.py` : classe `Utilisateur`

## Lancer le programme

```bash
python main.py
```
ou bien 

```bash
py -3 main.py
```