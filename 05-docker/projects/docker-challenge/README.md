# Multi-Container Application

## Overview

A multi-container web application orchestrated using Docker
Compose, featuring a Python Flask backend, Redis-based
visit tracking and NGINX load balancing.

The application separates request handling from data storage,
allowing multiple Flask instances to share application state
through a central Redis instance.

## Architecture

![Architecture Diagram](diagrams/architecture.drawio.svg)

All services communicate through an internal Docker network.
Only NGINX publishes a port to the host.

### Request Flow

1. A client sends an HTTP request to NGINX on port 5002.
2. NGINX forwards the request to one of the Flask instances.
3. Flask connects to Redis using Docker's internal service
   name resolution.
4. Redis increments the shared visit counter.
5. Flask returns the updated count through NGINX to the client.

## Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Application containerisation |
| Docker Compose | Multi-container orchestration |
| Python / Flask | Application backend |
| Redis | Shared application state |
| NGINX | Reverse proxy and load balancing |

## Implementation

- Built a lightweight Python application image using
  a slim base image.
- Configured container-to-container communication using
  Docker's internal DNS.
- Externalised Redis connection settings through
  environment variables.
- Configured a named volume to persist Redis data.
- Configured horizontal scaling and NGINX request distribution
  across Flask replicas.

## Running the Application

### Prerequisites

- Docker
- Docker Compose

Build and start the application with three Flask replicas:

```bash
docker compose up -d --build --scale web=3
```

Verify running containers:

```bash
docker compose ps
```

### Application Endpoints

| Endpoint | Description |
|---|---|
| `http://localhost:5002/` | Application home page |
| `http://localhost:5002/count` | Shared visit counter |

### Verification

The home page displayed the Flask welcome message.

![Flask welcome page](screenshots/homepage.png)

The visit count increased each time I refreshed `/count` and
persisted after I restarted the containers.

![Visit counter showing 115 views](screenshots/count-page.png)

### Shutdown

Stop and remove containers while retaining the named volume:

```bash
docker compose down
```

## Technical Learnings

- Container ports and published host ports serve different purposes.
- Persistent storage allows saved application data to survive
  container replacement.
- Separating application state from request handling enables
  multiple application instances to share the same data.
- Horizontal scaling and load balancing solve different but
  complementary problems.
- Container startup does not guarantee application readiness.

## Project Status

This application demonstrates container orchestration,
persistent storage and load balancing in a local development
environment.
