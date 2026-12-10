"""Exercice 6 : rapport d'activité des utilisateurs JSONPlaceholder.

Utilisation :
    python rapport.py                     # rapport.csv + rapport.json pour tous
    python rapport.py --user 3            # un seul utilisateur
    python rapport.py --format csv        # seulement le CSV (ou json)

Requêtes HTTP envoyées : 5 (une par route : /users, /posts, /comments,
/todos, /albums), hors nouvelles tentatives en cas de panne.
"""
import argparse
import csv
import json
import sys
from collections import Counter

import api

CHAMPS = ["id", "nom", "ville", "articles", "commentaires_recus",
          "taches", "taux_termine", "albums"]


def charger_donnees():
    """Récupère toutes les ressources : une seule requête par route."""
    return {
        "users": api.get_users(),
        "posts": api.get_posts(),
        "comments": api.get_comments(),
        "todos": api.get_todos(),
        "albums": api.get_albums(),
    }


def calculer_stats(donnees):
    """Renvoie une liste de dictionnaires (une ligne par utilisateur)."""
    # Auteur de chaque article, pour rattacher les commentaires à un utilisateur
    auteur_du_post = {p["id"]: p["userId"] for p in donnees["posts"]}

    articles = Counter(p["userId"] for p in donnees["posts"])
    commentaires = Counter(auteur_du_post[c["postId"]] for c in donnees["comments"])
    taches = Counter(t["userId"] for t in donnees["todos"])
    terminees = Counter(t["userId"] for t in donnees["todos"] if t["completed"])
    albums = Counter(a["userId"] for a in donnees["albums"])

    lignes = []
    for u in donnees["users"]:  # aucun id ni nombre d'utilisateurs en dur
        uid = u["id"]
        taux = round(100 * terminees[uid] / taches[uid], 1) if taches[uid] else 0.0
        lignes.append({
            "id": uid,
            "nom": u["name"],
            "ville": u["address"]["city"],
            "articles": articles[uid],
            "commentaires_recus": commentaires[uid],
            "taches": taches[uid],
            "taux_termine": taux,
            "albums": albums[uid],
        })

    # Tri par commentaires reçus décroissant (puis par id en cas d'égalité)
    lignes.sort(key=lambda l: (-l["commentaires_recus"], l["id"]))
    return lignes


def exporter_csv(lignes, fichier="rapport.csv"):
    with open(fichier, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CHAMPS)
        writer.writeheader()
        writer.writerows(lignes)
    print(f"Fichier {fichier} écrit ({len(lignes)} ligne(s)).")


def exporter_json(lignes, fichier="rapport.json"):
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(lignes, f, indent=4, ensure_ascii=False)
    print(f"Fichier {fichier} écrit ({len(lignes)} entrée(s)).")


def afficher_resume(lignes):
    # Activité = articles + commentaires reçus + tâches + albums
    def activite(l):
        return l["articles"] + l["commentaires_recus"] + l["taches"] + l["albums"]

    max_activite = max(activite(l) for l in lignes)
    plus_actifs = [l["nom"] for l in lignes if activite(l) == max_activite]
    moyenne = sum(l["taux_termine"] for l in lignes) / len(lignes)

    print("\n===== Résumé =====")
    if len(plus_actifs) == 1:
        print(f"Utilisateur le plus actif : {plus_actifs[0]} (score {max_activite})")
    else:
        print(f"Utilisateurs les plus actifs (égalité, score {max_activite}) : "
              + ", ".join(plus_actifs))
    print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
    print(f"Requêtes HTTP envoyées : {api.nb_requetes}")


def main():
    parser = argparse.ArgumentParser(description="Rapport d'activité JSONPlaceholder")
    parser.add_argument("--user", type=int, help="id d'un seul utilisateur")
    parser.add_argument("--format", choices=["csv", "json"],
                        help="un seul format d'export (par défaut : les deux)")
    args = parser.parse_args()

    try:
        donnees = charger_donnees()
    except api.ErreurAPI as e:
        print(f"Impossible de générer le rapport : {e}")
        sys.exit(1)

    lignes = calculer_stats(donnees)

    if args.user is not None:
        lignes = [l for l in lignes if l["id"] == args.user]
        if not lignes:
            print(f"Aucun utilisateur avec l'id {args.user}.")
            sys.exit(1)

    if args.format in (None, "csv"):
        exporter_csv(lignes)
    if args.format in (None, "json"):
        exporter_json(lignes)

    afficher_resume(lignes)


if __name__ == "__main__":
    main()
