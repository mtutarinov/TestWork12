# Docker Application

## Getting Started

This document will guide you through setting up and running the application using Docker.

## Prerequisites

* Docker installed on your machine
* Docker Compose installed on your machine

## Build the Container

To build the Docker container, run the following command:

```bash
    docker compose build
```

## Run the Container
To start the application, execute:
```bash
    docker compose up
```

## API Endpoints
* Parse Quotes
POST http://localhost:80/parse-quotes-task  
* Get All Quotes
GET http://localhost:80/quotes
* Get Quotes with Parameters
GET http://localhost:80/quotes?tag=life&author=MarkTwein
