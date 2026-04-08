from bibliotheque import Bibliotheque
from stockage import StockageJSON


def afficher_menu() -> None:
    print("\n===== Gestion de Bibliotheque =====")
    print("1. Ajouter un livre")
    print("2. Supprimer un livre")
    print("3. Afficher la liste des livres")
    print("4. Rechercher un livre")
    print("5. Ajouter un utilisateur")
    print("6. Afficher les utilisateurs")
    print("7. Emprunter un livre")
    print("8. Retourner un livre")
    print("9. Verifier la disponibilite d'un livre")
    print("0. Quitter")


def lire_texte(message: str) -> str:
    valeur = input(message).strip()
    while not valeur:
        print("Valeur invalide. Veuillez reessayer.")
        valeur = input(message).strip()
    return valeur


def executer() -> None:
    stockage = StockageJSON("bibliotheque.json")
    bibliotheque: Bibliotheque = stockage.charger()

    actions = {
        "1": lambda: bibliotheque.ajouter_livre(
            lire_texte("Titre: "), lire_texte("Auteur: ")
        ),
        "2": lambda: bibliotheque.supprimer_livre(lire_texte("Titre du livre a supprimer: ")),
        "3": bibliotheque.afficher_livres,
        "4": lambda: bibliotheque.rechercher_livre(lire_texte("Mot-cle (titre/auteur): ")),
        "5": lambda: bibliotheque.ajouter_utilisateur(lire_texte("Nom utilisateur: ")),
        "6": bibliotheque.afficher_utilisateurs,
        "7": lambda: bibliotheque.emprunter_livre(
            lire_texte("Titre du livre: "), lire_texte("Nom utilisateur: ")
        ),
        "8": lambda: bibliotheque.retourner_livre(lire_texte("Titre du livre a retourner: ")),
        "9": lambda: bibliotheque.verifier_disponibilite(lire_texte("Titre du livre: ")),
    }

    while True:
        afficher_menu()
        choix = input("Votre choix: ").strip()

        if choix == "0":
            stockage.sauvegarder(bibliotheque)
            print("Donnees sauvegardees. Au revoir !")
            break

        action = actions.get(choix)
        if not action:
            print("Choix invalide. Veuillez reessayer.")
            continue

        resultat = action()
        print(resultat)
        stockage.sauvegarder(bibliotheque)
        input("\nAppuyez sur Entree pour continuer...")


if __name__ == "__main__":
    executer()
