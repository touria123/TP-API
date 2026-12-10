# TP 1 – Utilisation d'une API (TMDB avec Postman)

- **Étudiante :** Touria SERRAKH
- **API utilisée :** [The Movie Database (TMDB)](https://developer.themoviedb.org/) – `https://api.themoviedb.org/3`
- **Outil :** Postman
- **Documentation publiée :** https://tp-tmdb-touria.docs.buildwithfern.com

## Contenu du dossier

| Fichier | Description |
|---|---|
| `TP TMDB.postman_collection.json` | Export de la collection Postman (toutes les requêtes du TP) |
| `README.md` | Réponses aux exercices |

## Configuration

Les requêtes utilisent deux variables d'environnement Postman :

| Variable | Valeur |
|---|---|
| `base_url` | `https://api.themoviedb.org/3` |
| `api_key` | clé API TMDB personnelle (**non publiée**) |

Pour rejouer les requêtes : importer la collection dans Postman, créer un environnement avec ces deux variables et le sélectionner.

## Organisation de la collection

```
TP TMDB
├── 1.1 - Recherche film par titre
├── 1.2 - Recherche avec filtres multiples
├── 2 - Détails d'un film
├── 3 - Recherche acteur par nom
├── 4 - Filmographie acteur
├── 5a - Films populaires page 1
├── 5b - Films populaires page 2
└── 6 - Comparaison notes/
    ├── 6a - Inception
    ├── 6b - Blood Diamond
    ├── 6c - Titanic
    ├── 6d - Shutter Island
    └── 6e - Le Loup de Wall Street
```

---

## Exercice 1.1 – Recherche d'un film par titre

**Objectif :** envoyer une requête GET pour rechercher un film par son titre.

**Requête :**
```
GET {{base_url}}/search/movie?api_key={{api_key}}&query=Inception&language=fr-FR
```

| Paramètre | Rôle |
|---|---|
| `api_key` | authentification auprès de l'API |
| `query` | titre recherché |
| `language` | langue des résultats (français) |

**Résultat :** `200 OK`
La réponse contient `page`, `total_pages`, `total_results` et une liste `results` des films correspondant au titre.
Le premier résultat est **Inception**, id TMDB **27205**.

---

## Exercice 1.2 – Recherche avec filtres multiples

**Objectif :** rechercher des films en appliquant plusieurs filtres (année de sortie, note TMDB…).

**Requête :**
```
GET {{base_url}}/discover/movie?api_key={{api_key}}&language=fr-FR&primary_release_year=2010&vote_average.gte=7&vote_count.gte=1000&sort_by=vote_average.desc
```

| Paramètre | Rôle |
|---|---|
| `primary_release_year=2010` | films sortis en 2010 |
| `vote_average.gte=7` | note supérieure ou égale à 7 (`gte` = *greater than or equal*) |
| `vote_count.gte=1000` | au moins 1000 votes (écarte les films peu connus) |
| `sort_by=vote_average.desc` | tri par note décroissante |

**Remarque :** l'endpoint `/search/movie` ne permet pas de filtrer par note. On utilise donc `/discover/movie`, prévu pour la recherche avec filtres.

**Résultat :** `200 OK`
Tous les films renvoyés sont sortis en 2010 et ont une note ≥ 7. Le premier est **Inception** (id 27205) : c'est le film de 2010 le mieux noté parmi ceux qui ont plus de 1000 votes.

---

## Exercice 2 – Détails d'un film

**Objectif :** utiliser l'id TMDB d'un film pour récupérer ses informations détaillées.

**Requête :**
```
GET {{base_url}}/movie/27205?api_key={{api_key}}&language=fr-FR&append_to_response=credits
```

L'id du film est placé **dans le chemin** de l'URL (`/movie/{id}`) : c'est la convention REST pour désigner une ressource précise.
Le paramètre `append_to_response=credits` ajoute la liste des acteurs et de l'équipe dans la même réponse.

**Résultat :** `200 OK`

| Information | Champ JSON | Valeur |
|---|---|---|
| Titre | `title` | Inception |
| Date de sortie | `release_date` | 2010-07-15 |
| Durée | `runtime` | 148 min |
| Genres | `genres` | Action, Science-Fiction, Aventure |
| Budget | `budget` | 160 000 000 $ |
| Note | `vote_average` | 8.373 / 10 |
| Synopsis | `overview` | Dom Cobb est un voleur spécialisé dans l'extraction : il vole des secrets dans le subconscient des gens pendant leur sommeil. |
| Acteurs | `credits.cast` | Leonardo DiCaprio, Joseph Gordon-Levitt, Elliot Page, Tom Hardy… |

---

## Exercice 3 – Rechercher un acteur par nom

**Objectif :** rechercher un acteur par son nom et obtenir son id TMDB.

**Requête :**
```
GET {{base_url}}/search/person?api_key={{api_key}}&query=Leonardo DiCaprio&language=fr-FR
```

**Résultat :** `200 OK`
Le premier élément de `results` est **Leonardo DiCaprio** :

| Champ | Valeur |
|---|---|
| `id` | **6193** |
| `name` | Leonardo DiCaprio |
| `known_for_department` | Acting |
| `known_for` | liste des films pour lesquels il est le plus connu |

---

## Exercice 4 – Filmographie d'un acteur

**Objectif :** utiliser l'id TMDB d'un acteur pour récupérer sa filmographie.

**Requête :**
```
GET {{base_url}}/person/6193/movie_credits?api_key={{api_key}}&language=fr-FR
```

**Résultat :** `200 OK`
La réponse contient deux listes :
- `cast` : les films dans lesquels l'acteur **joue** (avec le titre, l'id, le personnage joué, la note…) ;
- `crew` : les films où il a eu un autre rôle (producteur, etc.).

Exemples de films trouvés dans `cast` :

| Film | Id TMDB |
|---|---|
| Titanic | 597 |
| Inception | 27205 |
| Blood Diamond | 1372 |
| Shutter Island | 11324 |
| Le Loup de Wall Street | 106646 |

---

## Exercice 5 – Films populaires actuels

**Objectif :** obtenir la liste des 30 films les plus populaires.

L'endpoint `/movie/popular` renvoie **20 films par page**. Pour en obtenir 30, il faut deux requêtes :

```
GET {{base_url}}/movie/popular?api_key={{api_key}}&language=fr-FR&page=1
GET {{base_url}}/movie/popular?api_key={{api_key}}&language=fr-FR&page=2
```

- la page 1 donne les films 1 à 20 ;
- la page 2 donne les films 21 à 40 : on garde les 10 premiers.

**Résultat :** `200 OK` pour les deux requêtes. Les films sont classés par popularité décroissante (champ `popularity`).

Classement observé le 10/12/2026 (il change chaque jour) :
- 1er : Zootopie 2
- 2e : Wicked : Partie II
- 3e : Avatar : De feu et de cendres
- 21e (1er de la page 2) : La Guerre des mondes (id 755898)

---

## Exercice 6 – Comparaison des notes des films d'un acteur

**Objectif :** comparer les notes TMDB de plusieurs films d'un même acteur.

**Démarche :**
1. Id de Leonardo DiCaprio : **6193** (exercice 3)
2. Récupération de ses films avec `/person/6193/movie_credits` (exercice 4)
3. Sélection de 5 films et de leurs ids
4. Une requête par film pour obtenir sa note :
```
GET {{base_url}}/movie/{id_film}?api_key={{api_key}}&language=fr-FR
```

**Résultats :**

| Film | Id TMDB | Note (`vote_average`) |
|---|---|---|
| Inception | 27205 | 8.373 |
| Blood Diamond | 1372 | 7.564 |
| Titanic | 597 | 7.9 |
| Shutter Island | 11324 | 8.2 |
| Le Loup de Wall Street | 106646 | 8.027 |

**Réponse – les trois films les mieux notés :**
1. 🥇 **Inception** – 8.373
2. 🥈 **Shutter Island** – 8.2
3. 🥉 **Le Loup de Wall Street** – 8.027

---

## Exercice 7 – Documentation Postman

**Objectif :** générer et publier la documentation de l'API à partir des requêtes réalisées.

**Démarche :**
1. Ajout d'une description à la collection, au dossier et à chaque requête (onglet *Docs*)
2. Enregistrement d'un exemple de réponse pour chaque requête (*Save as example*)
3. Publication avec **Publish docs site**, sans environnement pour ne pas publier la clé API

**Lien :** https://tp-tmdb-touria.docs.buildwithfern.com

**Question : mon URL est-elle bien publiée et accessible depuis le web ?**
**Oui.** Le déploiement est indiqué « Successful ». J'ai ouvert le lien dans une fenêtre de navigation privée, sans être connectée à Postman, et la documentation s'affiche avec toutes les requêtes de la collection.

**Remarque :** le bouton « Send request » de la documentation publique renvoie une erreur `403`. C'est normal : la clé API n'est volontairement pas publiée (elle reste dans une variable d'environnement Postman), donc l'API refuse la requête.
