"""Exercice 3 : Combiner plusieurs ressources.

Version optimisée : chaque route n'est appelée qu'une seule fois.
Nombre total de requêtes HTTP envoyées : 3 (/users, /posts, /comments).
(Une version naïve appellerait /posts/{id}, /users/{id} et /posts/{id}/comments
pour chaque article, soit des centaines de requêtes.)
"""
from collections import Counter

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Chargement des données : 3 requêtes au total ---
users = requests.get(f"{BASE_URL}/users").json()
posts = requests.get(f"{BASE_URL}/posts").json()
comments = requests.get(f"{BASE_URL}/comments").json()

# Index pour faire les "jointures" rapidement
users_par_id = {u["id"]: u for u in users}
posts_par_id = {p["id"]: p for p in posts}
nb_comments_par_post = Counter(c["postId"] for c in comments)


# Q1 : afficher un article
def afficher_article(post_id):
    post = posts_par_id[post_id]
    auteur = users_par_id[post["userId"]]
    print(f"Titre   : {post['title']}")
    print(f"Auteur  : {auteur['name']}")
    print(f"Comment.: {nb_comments_par_post[post_id]}")


afficher_article(1)

# Q2 : utilisateur dont les articles ont reçu le plus de commentaires
comments_par_user = Counter()
for post in posts:
    comments_par_user[post["userId"]] += nb_comments_par_post[post["id"]]
meilleur_id, total = comments_par_user.most_common(1)[0]
print(f"\nPlus commenté : {users_par_id[meilleur_id]['name']} ({total} commentaires)")
# Remarque : JSONPlaceholder donne 5 commentaires à chaque article et 10 articles
# à chaque utilisateur, donc tous sont à égalité (50) ; most_common renvoie le premier.

# Q3 : domaines des e-mails des commentateurs des articles de l'utilisateur n°1
posts_user1 = {p["id"] for p in posts if p["userId"] == 1}
domaines = sorted({c["email"].split("@")[1] for c in comments if c["postId"] in posts_user1})
print("\nDomaines des commentateurs de l'utilisateur 1 :")
for d in domaines:
    print(" ", d)
