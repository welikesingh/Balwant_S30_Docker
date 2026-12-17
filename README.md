# Docker Notes

## Table of Contents

1. [Install Docker](#1-install-docker)
2. [Docker Architecture](#2-docker-architecture)
3. [Docker Compose Overview](#3-docker-compose-overview)
4. [Run Containers from Docker Hub Images](#4-run-containers-from-docker-hub-images)
5. [Example 5 – Run a Program](#5-example-5--run-a-program)
6. [Example 6 – FastAPI + CORS](#6-example-6--fastapi--cors)
7. [Example 7 – Apache httpd Web Server](#7-example-7--apache-httpd-web-server)
8. [Cleanup Commands](#8-cleanup-commands)

---

## 1. Install Docker

Refer to [1_Install_.txt](1_Install_.txt).

---

## 2. Docker Architecture

![Docker Architecture Overview](<2_Docker Architecture Overview Infographic.png>)

---

## 3. Docker Compose Overview

![Docker Compose Overview](<3_Docker Compose Cheat Sheet Infographic.png>)

---

## 4. Run Containers from Docker Hub Images

```bash
docker run python:3.12-slim /bin/sh
docker run -dit python:3.12-slim /bin/sh
docker run -dit python:3.12-slim
```

Run a named container in the background, then open a shell inside it:

```bash
# Syntax
docker run -d --name <container_name> <image_name>

# Example
docker container run -dit --name python-cont python:3.12-slim
docker exec -it python-cont /bin/bash
```

**Common flags**

| Flag | Meaning |
|------|---------|
| `-d` | Detached: run in the background |
| `-i` | Interactive: keep STDIN open |
| `-t` | Allocate a pseudo-terminal (TTY) |
| `--name` | Give the container a name |
| `-p host:container` | Map a host port to a container port |

---

## 5. Example 5 – Run a Program

```bash
cd 5_runProgram
docker build -t myapp5:v1 .
```

```bash
docker container run -dit --name myapp5-cont myapp5:v1
docker exec -it myapp5-cont /bin/sh
```

```bash
docker run -dit --name myapp6-cont myapp5:v1 /bin/sh
docker exec -it myapp6-cont /bin/sh
```

```bash
docker container run -dit --name myapp7-cont myapp5:v1 /bin/sh
docker exec -it myapp7-cont /bin/sh
```

### Default CMD vs. overriding it

The main difference between these two commands is **which process runs inside the container when it starts**.

```bash
# Starts the container with the default CMD and/or ENTRYPOINT defined in the image
docker container run -dit --name myapp5-cont myapp5:v1

# /bin/sh overrides the default CMD in the image:
# it starts a shell instead of your Python application
docker run -dit --name myapp6-cont myapp5:v1 /bin/sh
```

### Override the ENTRYPOINT

```bash
docker run -dit --name myapp6-cont --entrypoint /bin/sh myapp5:v1
```

> **Note:** Container names must be unique. Remove an existing container (`docker rm -f myapp6-cont`) before you reuse its name.

---

## 6. Example 6 – FastAPI + CORS

```powershell
cd .\6_FastAPI\
```

### Without Docker

```bash
# Terminal 1: backend
uvicorn cors_FastAPI:app --reload --port 8000

# Terminal 2: frontend
python -m http.server 5500
```

Open: <http://127.0.0.1:5500/index.html>

### With Docker

```bash
docker build -t fastapi-cors2:v1 .
docker container run -dit --name fastapi2-cont -p 8000:8000 fastapi-cors2:v1
```

Check the API in your browser:

| URL | Expected result |
|-----|-----------------|
| <http://127.0.0.1:8000/> | `{"message":"Welcome to FastAPI"}` |
| <http://127.0.0.1:8000/api/data> | Course data JSON |
| <http://127.0.0.1:8000/docs> | Swagger UI |

In a second terminal, serve the frontend from the same folder:

```bash
python -m http.server 5500
```

Open <http://127.0.0.1:5500/index.html> and click **Call FastAPI**.
You should get a **CORS error** (check DevTools → Console).

### Fix CORS

1. Uncomment lines 7–17 (the `CORSMiddleware` block) in `cors_FastAPI.py`.
2. Rebuild and rerun the container:

   ```bash
   docker rm -f fastapi2-cont
   docker build -t fastapi-cors2:v1 .
   docker run -d --name fastapi2-cont -p 8000:8000 fastapi-cors2:v1
   ```

3. Refresh <http://127.0.0.1:5500/index.html>. The API response now appears.

---

## 7. Example 7 – Apache httpd Web Server

Run httpd without a port mapping (only reachable from inside Docker):

```bash
docker container run -dit --name web1-cont httpd
docker exec -it web1-cont /bin/sh
```

Run httpd with port 80 mapped to the host:

```bash
docker container run -dit --name web2-cont -p 80:80 httpd
docker exec -it web2-cont /bin/sh
```

Build and run a custom httpd image:

```bash
cd 7_web_httpd
docker build -t web3-httpd:v1 .
docker container run -dit --name web3-cont -p 7000:80 web3-httpd:v1
```

Open: <http://localhost:7000/index.html>

---

## 8. Cleanup Commands

> **Warning:** These commands delete **all** containers and images on this machine.

```bash
# Delete all containers (running and stopped)
docker container rm -f $(docker container ls -a -q)

# Remove all images
docker image rm $(docker image ls -q)
```
