[![Python CI Pipeline](https://github.com/Ritika8151/notes-app/actions/workflows/ci.yml/badge.svg)](https://github.com/Ritika8151/notes-app/actions/workflows/ci.yml)
# Notes App – Flask + Docker

A simple Notes Web App built using Python Flask and Docker.

## Features
- Welcome message at `/`
- View notes at `/notes`
- Application health check at `/health`
- Docker container support

## Technologies Used
- Python
- Flask
- Docker
- Git & GitHub

## Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/Ritika8151/notes-app
cd notes-app
```

### 2. Create virtual environment
```bash
python -m venv venv
```

### 3. Activate environment (Windows)
```bash
venv\Scripts\activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run application
```bash
python app.py
```

Open http://localhost:5000

## Run Using Docker

### Build Docker image
```bash
docker build -t notes-app .
```

### Run Docker container
```bash
docker run -d -p 8000:5000 --name notes-container notes-app
```

Open http://localhost:8000

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Welcome message |
| `/notes` | Display notes |
| `/health` | Health status |

## Stop Container
```bash
docker stop notes-container
```

## Author
Ritika


## Run with Docker Compose

1. Create a `.env` file using `.env.example`.
2. Run the application and PostgreSQL database:

```bash
docker compose up --build -d
```

3. Check running services:

```bash
docker compose ps
```

4. Access the application:

http://localhost:8000

## API Endpoints

- GET /notes - View all notes
- POST /notes - Create a new note
- GET /health - Check application health

## Stop Services

```bash
docker compose down
```

PostgreSQL data is stored in a named Docker volume and persists across container restarts.
