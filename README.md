# Distributed Flask Application with NGINX and PostgreSQL

A small distributed system built with Docker: an NGINX load balancer distributes HTTP requests across two Flask containers, and both containers write request records to one shared PostgreSQL database.

## Architecture

```
Client (curl / browser)
        |
        v
  localhost:8080
        |
      NGINX  (reverse proxy, round-robin load balancer)
     /     \
 Flask 1   Flask 2   (two containers, internal port 5000)
     \     /
   PostgreSQL        (shared database, persistent named volume)
```

All four containers run on one Docker network (`app-network`) and reach each other by service name (`flask-1`, `flask-2`, `postgres`), not by IP address.

## Technologies

Docker, Docker Compose, Flask (Python 3.13), PostgreSQL 17, NGINX

## Run it

Requirements: Docker Desktop (with Docker Compose).

```
docker compose up -d --build
docker compose ps
```

## Test it

```
curl http://localhost:8080
```

Run it several times. Each response shows an increasing request number (from the shared database) and the ID of the Flask container that handled it. The IDs alternate between the two containers, which shows round-robin load balancing.

Check the stored rows:

```
docker compose exec postgres psql -U appuser -d appdb -c "SELECT * FROM requests;"
```

## Persistence

Database data lives in the named volume `postgres-data`. It survives `docker compose down` followed by `docker compose up -d`. Do not use `docker compose down -v`, because that deletes the volume and the stored data.

## Stop it

```
docker compose down
```

## Project files

| File | Purpose |
|---|---|
| `app.py` | Flask app that logs each request into PostgreSQL |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Builds the Flask image |
| `nginx.conf` | Load balancer configuration |
| `compose.yaml` | Describes all four services, the network and the volume |

## Note

The database credentials in `compose.yaml` and `app.py` are demo values for local use only. Do not reuse them in a real deployment.
