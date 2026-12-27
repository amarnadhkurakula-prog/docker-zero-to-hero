# Day 02 — Docker Architecture

Today I learned what Docker is, how it works and the basic commands.

## 1. What is Docker?

Docker is a containerization platform that gives us an easier way to containerize applications. Using Docker, we can build images, run images to create containers, and share images through registries such as Docker Hub.

## 2. Docker architecture

![Docker client, host, daemon and registry](diagrams/docker-architecture.png)

Docker architecture mainly has three parts:

- **Docker client:** The place from which we send commands like docker build, docker pull and docker run. The client sends requests to the Docker daemon.
- **Docker host:** The machine or environment where Docker Engine runs. Examples include an EC2 instance or a personal laptop.
- **Docker registry:** A place to store and share images. Registries or repositories may be public or private.

**Docker daemon:** Listens for Docker API requests and manages Docker objects like images, containers, networks and volumes.

## 3. Understanding an image name

Example: `amar/paytm:bus`

| Part | Meaning |
| --- | --- |
| amar | Docker Hub namespace/account in this example |
| paytm | Repository name |
| bus | Tag identifying an image version or variant |

This is an illustrative image name, not a claim that the repository exists.

## 4. Why do we need an image?

Suppose I want to set up SonarQube or Tomcat.

Traditionally I may need to provision an EC2 instance, install Java, download the application, configure it and start it.

An image can already include the application and required runtime and dependencies. Instead of manually installing all those files every time, I can pull and run an appropriate image. Application-specific configuration or external services may still be needed.

![Traditional setup compared with using an image](diagrams/why-images.png)

## 5. Docker commands

See [my Docker command notes](commands.md) and [hands-on practice](hands-on.md).

Next: [Day 03 — Dockerfile](../Day-03-Dockerfile/).
