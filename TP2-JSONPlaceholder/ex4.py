"""Exercice 4 : Créer, modifier, supprimer."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

# Q1 : POST
nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
print("POST   :", reponse.status_code, "- id attribué :", reponse.json()["id"])
# Code 201 Created : la requête a créé une nouvelle ressource.
# 200 OK signifie seulement « succès », 201 précise qu'une ressource a été créée.

# Q2 : PUT (remplacement complet) puis PATCH (modification partielle)
reponse_put = requests.put(f"{BASE_URL}/posts/1", json={"title": "Titre PUT"}, headers=HEADERS)
print("\nPUT    :", reponse_put.status_code, reponse_put.json())
reponse_patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Titre PATCH"}, headers=HEADERS)
print("PATCH  :", reponse_patch.status_code, reponse_patch.json())
# Avec PUT, la ressource est remplacée par ce qu'on envoie : body et userId disparaissent
# (il ne reste que title et id). Avec PATCH, seuls les champs envoyés sont modifiés.

# Q3 : DELETE
reponse = requests.delete(f"{BASE_URL}/posts/1")
print("\nDELETE :", reponse.status_code, "- corps :", reponse.json())

# Q5 : vérifier l'en-tête Content-Type envoyé
print("\nEn-tête envoyé :", reponse_patch.request.headers["Content-Type"])
