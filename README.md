# BricobaTech

BricobaTech est un MVP e-commerce belge pour `bricobatech.be`, centré sur les matériaux de construction, le bricolage, l’outillage et les solutions d’énergie verte: pompes à chaleur, chaudières, boilers thermodynamiques, ventilation, plomberie, isolation et accessoires HVAC.

Le projet utilise une identité originale orientée technique et rénovation durable. Les textes, marques et produits de démonstration sont fictifs ou génériques.

## Stack

- Frontend: Nuxt 3, Tailwind CSS, Pinia, composables `useFetch`/`$fetch`
- Backend: Django 5, Django REST Framework, Simple JWT
- Base de données: PostgreSQL
- Conteneurs: Docker Compose, backend, frontend, postgres, Nginx optionnel
- Qualité: ESLint/Prettier côté frontend, Ruff côté backend
- Tests: Django TestCase côté backend, Vitest côté frontend

## Prérequis

- Docker et Docker Compose
- Git
- Node 22 et Python 3.12 uniquement si lancement hors Docker

## Démarrage Docker

```bash
cp .env.example .env
docker compose up --build
```

Services:

- Frontend: http://localhost:3001
- Backend API: http://localhost:8001/api
- Admin Django: http://localhost:8001/admin
- PostgreSQL: localhost:5433
- Nginx optionnel: `docker compose --profile proxy up --build`

Les ports internes restent standards dans Docker: Nuxt `3000`, Django `8000`, PostgreSQL `5432`.
Les ports exposés côté Windows sont décalés pour éviter les conflits locaux fréquents.

Pour revenir aux ports classiques:

```bash
POSTGRES_PUBLIC_PORT=5432 \
BACKEND_PUBLIC_PORT=8000 \
FRONTEND_PUBLIC_PORT=3000 \
NUXT_PUBLIC_API_BASE=http://localhost:8000/api \
docker compose up --build
```

Nuxt utilise `NUXT_API_BASE_INTERNAL=http://backend:8000/api` côté serveur pour les rendus SSR dans Docker.

Le backend lance au démarrage:

```bash
python manage.py makemigrations users catalog promotions cart orders blog store
python manage.py migrate
python manage.py seed_demo
```

## Seed demo

Commande manuelle:

```bash
docker compose exec backend python manage.py seed_demo
```

Le seed crée:

- BricobaTech Forest, Chaussée de Bruxelles 123, 1190 Forest
- Taxonomie complète avec sous-catégories techniques
- Marques fictives
- Plus de 40 produits de démonstration
- Promotions actives
- Articles de conseils
- Admin de démo si `CREATE_DEMO_ADMIN=true`

Accès admin par défaut:

- Email: `admin@bricobatech.be`
- Mot de passe: `admin1234`

## Variables

Voir `.env.example`.

Ne jamais committer `.env`. Les secrets de production doivent être injectés par l’environnement.

## API principale

- `GET /api/categories/`
- `GET /api/categories/{slug}/`
- `GET /api/products/`
- `GET /api/products/{slug}/`
- `GET /api/products/featured/`
- `GET /api/products/promos/`
- `GET /api/products/green-energy/`
- `GET /api/search/?q=`
- `GET /api/promotions/`
- `GET /api/blog/`
- `GET /api/blog/{slug}/`
- `GET /api/store/`
- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `POST /api/auth/refresh/`
- `GET /api/cart/`
- `POST /api/cart/items/`
- `PATCH /api/cart/items/{id}/`
- `DELETE /api/cart/items/{id}/`
- `POST /api/orders/`
- `GET /api/orders/`
- `GET /api/orders/{id}/`

Filtres produits:

- `category`, `price_min`, `price_max`, `brand`, `promo`, `featured`, `green_energy`, `prime`
- `availability`, `retrait`, `livraison`, `q`
- `sort`: `prix-asc`, `prix-desc`, `nouveaute`, `promo`, `mieux-notes`

## Commandes utiles

Backend:

```bash
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py seed_demo
docker compose exec backend python manage.py test
docker compose exec backend ruff check .
```

Frontend:

```bash
docker compose exec frontend npm run dev
docker compose exec frontend npm run build
docker compose exec frontend npm run lint
docker compose exec frontend npm run test
```

## Structure

```text
backend/
  config/
  apps/
    users/
    catalog/
    cart/
    orders/
    blog/
    store/
    promotions/
frontend/
  components/
  composables/
  pages/
  stores/
  types/
nginx/
docker-compose.yml
.env.example
```

## Notes MVP

- Paiement simulé: les commandes restent en statut `pending`.
- Images produits: placeholders non propriétaires.
- Un seul magasin physique: BricobaTech Forest.
- L’architecture est prête pour `fr-BE`, avec extension néerlandais/anglais prévue plus tard.
- Les pages SEO incluent titres, descriptions, robots, sitemap et JSON-LD pour produit, commerce local et articles.

## Prochaines améliorations

- Paiement réel et emails transactionnels
- Stock multi-emplacement si d’autres magasins sont ajoutés
- Gestion complète favoris côté compte client
- Internationalisation NL/EN
- Import catalogue fournisseur et médias produits réels
- Règles de primes énergie plus détaillées par région belge
