# DrawGuess AI

IA qui devine les dessins des utilisateurs et apprend progressivement de leurs retours.

## Architecture

```
┌─────────────┐     WebSocket/REST     ┌─────────────┐
│   Frontend  │ ◄────────────────────► │   Backend   │
│  Next.js 15 │                        │   FastAPI   │
└─────────────┘                        └──────┬──────┘
                                              │
                    ┌─────────────────────────┼─────────────────────────┐
                    │                         │                         │
              ┌─────▼─────┐            ┌──────▼──────┐           ┌──────▼──────┐
              │   Redis   │            │ PostgreSQL  │           │   Celery    │
              │ Cache/WS  │            │  Drawings   │           │  Training   │
              └───────────┘            └─────────────┘           └──────┬──────┘
                                                                          │
                                                                   ┌──────▼──────┐
                                                                   │  PyTorch    │
                                                                   │  CNN Model  │
                                                                   └─────────────┘
```

## Stack technique

| Couche       | Technologie                          | Rôle                              |
|--------------|--------------------------------------|-----------------------------------|
| Frontend     | Next.js 15, React 19, TypeScript     | Canvas de dessin, UI temps réel   |
| Backend      | FastAPI, Python 3.12                 | API REST + WebSocket              |
| ML           | PyTorch 2.x, torchvision             | Reconnaissance + fine-tuning      |
| Middleware   | Redis 7, Celery 5                    | Cache, broker, jobs async         |
| Database     | PostgreSQL 16                        | Stockage dessins et labels        |
| Infra        | Docker Compose                       | Orchestration locale              |

## Structure du projet

```
adam_code/
├── frontend/          # Application Next.js (canvas + UI)
├── backend/           # API FastAPI (prédiction + feedback)
├── ml/                # Pipeline ML (modèle, entraînement, inférence)
├── shared/            # Schémas Pydantic / types partagés
├── docker-compose.yml
└── .env.example
```

## Démarrage rapide

### Prérequis

- Docker & Docker Compose
- Node.js 22+ (pour le frontend en dev)
- Python 3.12+ (pour le backend en dev)

### 1. Configuration

```bash
cp .env.example .env
```

### 2. Lancer l'infrastructure

```bash
docker compose up -d postgres redis
```

### 3. Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 4. Worker Celery (entraînement async)

```bash
cd backend
celery -A app.worker worker --loglevel=info
```

### 5. Frontend

```bash
cd frontend
npm install
npm run dev
```

Ouvrir [http://localhost:3000](http://localhost:3000).

## Flux utilisateur

1. L'utilisateur dessine sur le canvas.
2. Le frontend envoie le tracé via WebSocket au backend.
3. Le modèle PyTorch prédit la catégorie en temps réel.
4. L'utilisateur confirme ou corrige la prédiction.
5. Le feedback est stocké en base ; Celery déclenche un re-entraînement quand assez de données sont collectées.

## API

| Méthode | Endpoint              | Description                    |
|---------|-----------------------|--------------------------------|
| WS      | `/ws/predict`         | Prédiction temps réel          |
| POST    | `/api/v1/feedback`    | Envoyer correction utilisateur |
| GET     | `/api/v1/categories`  | Liste des catégories connues   |
| GET     | `/api/v1/stats`       | Statistiques d'apprentissage   |
| GET     | `/health`             | Health check                   |

## Licence

MIT
