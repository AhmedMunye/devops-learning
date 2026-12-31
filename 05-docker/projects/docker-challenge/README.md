# Multi-Container Web Application with Flask, Redis and NGINX

## Project Overview

As part of the Containers and Docker module at CoderCo DevOps Academy, I containerised a Python Flask web application, integrated Redis to store a page visit counter and configured NGINX to distribute incoming requests across multiple Flask containers.

This project demonstrates the practical application of containerisation, Docker networking, persistent storage, environment variables, horizontal scaling and load balancing.

## Objectives

- Build a Docker image containing a Flask application and its dependencies.
- Configure Redis as a key-value store to maintain a page visit counter.
- Use Docker Compose to manage multiple interconnected containers.
- Configure a named volume to persist Redis data beyond the container lifecycle.
- Use environment variables to configure the connection between Flask and Redis.
- Scale the Flask application horizontally and configure NGINX as a reverse proxy and load balancer.

## Technologies Used

- Docker: Build images and run containerised applications.
- Docker Compose: Define and manage multiple containerised services.
- Python: Implement the application logic.
- Flask: Provide the web application and HTTP routes.
- Redis: Store and increment the page visit counter.
- NGINX: Distribute incoming HTTP requests across Flask containers.

## Architecture

The project consists of three services managed by Docker Compose: NGINX, Flask and Redis.

NGINX is the entry point for incoming HTTP requests, multiple Flask containers handle application requests, and a shared Redis instance maintains the visit counter.

### Request Flow

1. A user accesses `http://localhost:5002/count` through a web browser.
2. The HTTP request reaches the NGINX container through the published port.
3. NGINX forwards the request to one of the available Flask containers.
4. Flask connects to Redis using the service name `redis` on port 6379 through the internal Docker network.
5. Redis increments the stored visit counter and returns the updated value.
6. Flask generates an HTTP response containing the updated visit count.
7. NGINX forwards the response to the user's browser.

Redis uses a named Docker volume mounted at `/data` to retain its persisted data when containers are recreated.

## Running the Application

From the project directory, build and start the services with three Flask replicas:

```bash
docker compose up -d --build --scale web=3
```

Verify the running containers:

```bash
docker compose ps
```

Access the application:

- `http://localhost:5002/` — Welcome page.
- `http://localhost:5002/count` — Page visit counter.

Stop and remove the containers while retaining the named volume:

```bash
docker compose down
```

## Project Result

Successfully containerised and connected a Flask web application with Redis, providing a working page visit counter.

Extended the application with persistent storage, environment-based configuration, horizontal scaling and NGINX load balancing.

## Key Learnings

- Docker images package applications and their dependencies, while containers are running instances of those images.
- Containers can communicate using service names and internal ports without publishing every port to the host.
- Named volumes allow persisted data to survive container removal and recreation.
- Environment variables separate application configuration from application code.
- Docker Compose manages multiple services through a single configuration file.
- Horizontal scaling increases the number of application instances, while load balancing distributes incoming requests between them.
- A running container does not necessarily mean the application inside it is ready to accept connections.

This project was implemented in a local learning environment.