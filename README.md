# Portfolio

> **In English.** This is the source code of my personal website, [gregoryeyraud.com](https://gregoryeyraud.com): a Django 5.2 site with PostgreSQL and plain JavaScript, no framework. On the home page, an animated graph links my projects and work experience to the technologies they use. The rest of this page is in French.

Le code de mon site personnel : **[gregoryeyraud.com](https://gregoryeyraud.com)**

Repris en 2026 avec un agent de code : je fixe le plan et les règles, je relis et je teste, l'agent écrit le code.

[![Page d'accueil du site : à gauche mon nom et une phrase de présentation, à droite un graphe qui relie projets, expériences et technologies](docs/apercu.jpg)](https://gregoryeyraud.com)

## Ce que fait le site

- **Un graphe animé** relie mes projets et mes expériences à leurs technologies. On peut attraper un point, ou cliquer sur un projet pour le lire. Il est dessiné en SVG, sans bibliothèque.
- **Tout le contenu vient de la base de données** et se modifie dans l'admin de Django. Ajouter un projet ne demande aucune ligne de code, et le graphe se met à jour seul.
- **Un formulaire de contact** envoie un mail et n'enregistre rien.
- **Le thème est clair ou sombre**, selon le réglage du système ou le choix du visiteur. Les animations s'arrêtent si le système demande moins de mouvement.

## Technologies

| Partie | Choix |
|---|---|
| Serveur | Python 3.12, Django 5.2 LTS, uvicorn (ASGI) |
| Base de données | PostgreSQL 18 |
| Interface | HTML, CSS et JavaScript, sans framework ni étape de compilation |
| Exécution | Docker Compose |

## Lancer le site en local

Il faut Git et Docker.

```bash
git clone https://github.com/EYRAUD-gregory/Portfolio.git
cd Portfolio
cp .env.example .env
docker compose up --build
```

Le site répond sur <http://localhost:8000>. La base est vide au départ. Dans un second terminal, créez un compte :

```bash
docker compose exec web python manage.py createsuperuser
```

Puis ajoutez un profil et des projets sur <http://localhost:8000/admin/>. Les mails du formulaire s'affichent dans les journaux au lieu de partir.

Pour lancer les tests :

```bash
docker compose exec web python manage.py test
```

## Sécurité et choix techniques

- **Le formulaire ne peut pas servir de relais de spam.** L'adresse du visiteur ne va que dans `Reply-To`, jamais en destinataire ni en expéditeur, et un test échoue si cela change. Cloudflare Turnstile et des limites d'envoi, par adresse et par jour, arrêtent les robots.
- **L'admin n'existe pas en ligne.** Le contenu se prépare en local, puis la commande `importer_contenu` remplace celui du site en une seule fois : tout passe, ou rien ne change.
- **Le navigateur ne charge que les fichiers du site et Turnstile.** Une politique de sécurité du contenu (CSP) refuse tout le reste, y compris un script ou un style écrit dans la page.
- **La configuration passe par des variables d'environnement.** Aucun secret dans le dépôt : gitleaks contrôle chaque commit.
- **Les versions sont épinglées** : dépendances Python, image Python et PostgreSQL.
- **Les conteneurs ont le minimum de droits.** L'application ne tourne pas en root, et la base ne publie aucun port.

En production, le site tourne sur un VPS, derrière un reverse proxy.

## Licence

Le code est sous [licence MIT](LICENSE). Les textes et les images du site ne sont pas concernés : ils restent réservés. La police Montserrat a sa propre licence, la [SIL Open Font License 1.1](static/vendor/montserrat/OFL.txt).
