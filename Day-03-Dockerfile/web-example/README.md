# Revision exercise — a tiny Python web application

This is a bonus practical example based on the concepts in the trainer's Day 03 article, written separately for my learning journey. It is an exercise I can try, not something I have already completed.

The app returns a small JSON message showing the lesson name. Flask is the Python web framework that supplies the HTTP application runtime.

## Build and run (Windows PowerShell)

Open PowerShell in this web-example folder.

```powershell
docker build -t docker-learning-web:v1 .
docker run -d --name day03-web -p 127.0.0.1:5000:5000 docker-learning-web:v1
docker logs day03-web
```

Open http://localhost:5000.

Expected response:

```json
{"lesson":"Day03","message":"Hello from Amar's Docker learning journey!"}
```

This is a local development server, not a production-ready web deployment. The host binding limits access to the laptop.

## Verify what each instruction did

```powershell
docker exec day03-web printenv LESSON_NAME
docker exec day03-web id
docker exec day03-web pwd
docker run --rm docker-learning-web:v1 --version
```

Expected: Day03, a numeric non-root user (10001), /app, and the Python version. The last command replaces CMD with --version while preserving ENTRYPOINT.

## Build-time and runtime values

```powershell
docker build --build-arg LESSON=Day03-review -t docker-learning-web:v2 .
docker run --rm --entrypoint printenv docker-learning-web:v2 LESSON_NAME
docker run --rm --entrypoint printenv -e LESSON_NAME=RuntimeReview docker-learning-web:v2 LESSON_NAME
```

Expected: Day03-review and then RuntimeReview. The ARG is explicitly assigned to ENV in the Dockerfile; runtime -e can override the resulting ENV value for a new container.

## Cleanup

```powershell
docker stop day03-web
docker rm day03-web
```

If port 5000 is busy or the container name is already in use, choose another available host port or name.

Build requires internet access for the Python base image and Flask dependencies. These are expected results, and I will verify them on my own Docker Desktop.
