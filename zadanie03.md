# Zadanie 03 — Dockerfile i obrazy

Autor: Igor Komar

## 1. Własne etykiety i pochodzenie warstw

komar@Igors-MacBook-Pro-2 breach-checker % docker inspect --format '{{json .Config.Labels}}' igor-frontend:v1
{"autor":"Igor Komar","data":"2026-11-06","maintainer":"Igor Komar"}



komar@Igors-MacBook-Pro-2 breach-checker % docker history igor-frontend:v1
IMAGE          CREATED          CREATED BY                                      SIZE      COMMENT
57e9b55b91eb   16 minutes ago   EXPOSE [80/tcp]                                 0B        buildkit.dockerfile.v0


## 2. RUN działa raz

komar@Igors-MacBook-Pro-2 breach-checker % docker build --no-cache -t igor-frontend:v2 ./frontend
[+] Building 9.3s (10/10) FINISHED                                                                                                                                                              

View build details: docker-desktop://dashboard/build/desktop-linux/desktop-linux/laiu5q7wyqwdvs6nt2v8otqn8
komar@Igors-MacBook-Pro-2 breach-checker % docker run -d --name zadanie03-1 -p 8090:80 igor-frontend:v2
a5cd986f5fc71ca4f30ef124b42104c5231fa0c488fd25b78d5a3b9a18d3df87
komar@Igors-MacBook-Pro-2 breach-checker % curl http://localhost:8090/build.txt
Fri Nov  6 13:20:14 UTC 2026
komar@Igors-MacBook-Pro-2 breach-checker % docker run -d --name zadanie03-2 -p 8091:80 igor-frontend:v2
e39661e9d6d526169332678ecc830141d4a4918fc1dd757c35126aab411bbb32
komar@Igors-MacBook-Pro-2 breach-checker % curl http://localhost:8091/build.txt
Fri Nov  6 13:20:14 UTC 2026
komar@Igors-MacBook-Pro-2 breach-checker % docker ps
CONTAINER ID   IMAGE                     COMMAND                  CREATED              STATUS              PORTS                                         NAMES
e39661e9d6d5   igor-frontend:v2          "/docker-entrypoint.…"   22 seconds ago       Up 22 seconds       0.0.0.0:8091->80/tcp, [::]:8091->80/tcp       zadanie03-2
a5cd986f5fc7   igor-frontend:v2          "/docker-entrypoint.…"   About a minute ago   Up About a minute   0.0.0.0:8090->80/tcp, [::]:8090->80/tcp       zadanie03-1
d4ebd7fc1d1f   polibudamcp-ekursy-zero   "./server"               5 months ago         Up 19 hours         0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp   ekursy-zero
komar@Igors-MacBook-Pro-2 breach-checker % 

## 3. Nadpisanie CMD

Do uzupełnienia podczas ćwiczenia.

## 4. Diagnoza błędnego COPY

Do uzupełnienia podczas ćwiczenia.

## 5. Usunięcie tagu a usunięcie obrazu

Do uzupełnienia podczas ćwiczenia.
