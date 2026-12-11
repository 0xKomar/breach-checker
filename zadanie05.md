# Zadanie 5

## 1. Healthcheck backendu

Podczas testu użyto tymczasowego pliku `/private/tmp/breach-checker-compose-test.yml`, który zmienia port frontendu na 8082, ponieważ port 8080 był zajęty. Konfiguracja w repozytorium nadal używa portu 8080.

```text
$ docker compose -f docker-compose.yml -f /private/tmp/breach-checker-compose-test.yml up -d --build
Container breach-checker-db-1 Starting 
 Container breach-checker-db-1 Started 
 Container breach-checker-db-1 Waiting 
 Container breach-checker-db-1 Healthy 
 Container breach-checker-backend-1 Starting 
 Container breach-checker-backend-1 Started 
 Container breach-checker-backend-1 Waiting 
 Container breach-checker-backend-1 Healthy 
 Container breach-checker-frontend-1 Starting 
 Container breach-checker-frontend-1 Started
```

```text
$ docker compose -f docker-compose.yml -f /private/tmp/breach-checker-compose-test.yml ps
NAME                        IMAGE                     COMMAND                  SERVICE    CREATED          STATUS                    PORTS
breach-checker-backend-1    breach-checker-backend    "python app.py"          backend    30 seconds ago   Up 24 seconds (healthy)   5000/tcp
breach-checker-db-1         postgres:16-alpine        "docker-entrypoint.s…"   db         30 seconds ago   Up 30 seconds (healthy)   5432/tcp
breach-checker-frontend-1   breach-checker-frontend   "/docker-entrypoint.…"   frontend   30 seconds ago   Up 19 seconds             127.0.0.1:8082->80/tcp
```

## 2. Trwałość bazy

```text
$ docker compose exec -T db psql -U breach -d breachdb -c "INSERT INTO leaked_hashes VALUES ('bc45408273d7e1914b741c3407b0b559764f7876');"
INSERT 0 1

$ curl -sS -X POST http://localhost:8080/api/check -H 'Content-Type: application/json' -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}

$ docker compose down
$ docker compose up -d
$ curl -sS -X POST http://localhost:8080/api/check -H 'Content-Type: application/json' -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}

$ docker compose down -v
$ docker compose up -d
$ curl -sS -X POST http://localhost:8080/api/check -H 'Content-Type: application/json' -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":false}

$ docker compose exec -T db psql -U breach -d breachdb -c 'SELECT count(*) FROM leaked_hashes;'
 count
-------
    89
(1 row)
```

