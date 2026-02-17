# -------------------------------
# Gestion de vente en Python
# -------------------------------

# Base de données des produits
produits = {
    1: {"nom": "Pain", "prix": 500, "stock": 20},
    2: {"nom": "Lait", "prix": 1500, "stock": 15},
    3: {"nom": "Sucre", "prix": 800, "stock": 30},
    4: {"nom": "Savon", "prix": 1200, "stock": 10},
}

# Historique des ventes
ventes = []


# Afficher les produits disponibles
def afficher_produits():
    print("\n--- LISTE DES PRODUITS ---")
    for pid, info in produits.items():
        print(f"{pid}. {info['nom']} - {info['prix']} FC - Stock: {info['stock']}")


# Enregistrer une vente
def vendre():
    afficher_produits()

    try:
        pid = int(input("\nID du produit à vendre: "))
        if pid not in produits:
            print("❌ Produit inexistant.")
            return

        quantite = int(input("Quantité: "))

        if quantite <= 0:
            print("❌ Quantité invalide.")
            return

        if quantite > produits[pid]["stock"]:
            print("❌ Stock insuffisant.")
            return

        # Calcul du total
        total = quantite * produits[pid]["prix"]

        # Mise à jour du stock
        produits[pid]["stock"] -= quantite

        # Sauvegarde dans l'historique
        ventes.append({
            "produit": produits[pid]["nom"],
            "prix": produits[pid]["prix"],
            "quantite": quantite,
            "total": total
        })

        print("\n✔ Vente enregistrée avec succès !")
        print(f"Produit : {produits[pid]['nom']}")
        print(f"Quantité : {quantite}")
        print(f"Total : {total} FC")
        print(f"Stock restant : {produits[pid]['stock']}")

    except ValueError:
        print("❌ Veuillez entrer un nombre valide.")


# Afficher l'historique des ventes
def afficher_ventes():
    print("\n--- HISTORIQUE DES VENTES ---")

    if len(ventes) == 0:
        print("Aucune vente enregistrée.")
        return

    for i, v in enumerate(ventes, start=1):
        print(f"{i}. {v['produit']} x{v['quantite']} = {v['total']} FC")


# Menu principal
def menu():
    while True:
        print("\n================================")
        print("     SYSTÈME DE GESTION DE VENTE")
        print("================================")
        print("1. Afficher les produits")
        print("2. Faire une vente")
        print("3. Voir l'historique des ventes")
        print("4. Quitter")

        choix = input("\nChoisissez une option : ")

        if choix == "1":
            afficher_produits()
        elif choix == "2":
            vendre()
        elif choix == "3":
            afficher_ventes()
        elif choix == "4":
            print("👋 Au revoir Ernest !")
            break
        else:
            print("❌ Choix invalide.")


# Lancer le programme
menu()