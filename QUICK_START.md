# Quick Start

## 1. Start the App

```bash
docker compose up -d
```

Open your browser at **http://localhost:3000**

---

## 2. All Service URLs

| Service | URL |
|---|---|
| **Frontend UI** | http://localhost:3000 |
| File Manager API | http://localhost:8001/docs |
| Validation Service | http://localhost:8002/docs |
| Transformation Service | http://localhost:8003/docs |
| Data Processor | http://localhost:8004/docs |
| Multi-Agent Module | http://localhost:8005/docs |
| Financial API | http://localhost:8006/docs |

---

## 3. Common Commands

```bash
# Start in background (preserves all data)
docker compose up -d

# Stop containers (keeps all data intact)
docker compose stop

# Rebuild after code changes (keeps all data)
docker compose up -d --build

# Rebuild a single service only
docker compose up -d --build multi-agent-module
```

---

## 4. Stop the App

```bash
docker compose down        # ✅ safe — removes containers, keeps data
docker compose down -v     # ❌ deletes ALL data (mysql, file store, ollama)
```
