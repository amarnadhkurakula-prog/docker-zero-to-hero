# Day 02 — Docker Architecture

This module explains Docker architecture, image naming, the purpose of images and basic Docker commands.

## 1. What is Docker?

Docker is a platform for building images and creating containers. Images can be stored and shared through registries such as Docker Hub.

## 2. Docker architecture

![Docker client, host, daemon and registry](diagrams/docker-architecture.png)

| Component | Purpose |
| --- | --- |
| Docker client | Sends commands such as docker build, docker pull and docker run. |
| Docker host | Runs Docker Engine and contains images and containers. |
| Docker daemon | Receives client requests and manages Docker objects. |
| Docker registry | Stores and distributes Docker images. |

Docker Desktop provides the Docker environment on a Windows laptop. Docker Hub is an example of a registry; organizations may also use Amazon ECR or Azure ACR.

When a user runs `docker run nginx`, the client sends the request to the daemon. If the image is not available locally, Docker normally pulls it from the registry, then creates and starts a container.

## 3. Understanding image names

Example: `amar/paytm:bus`

| Part | Meaning |
| --- | --- |
| amar | Example namespace |
| paytm | Repository name |
| bus | Image tag |

This is an illustrative image name.

## 4. Why do we need images?

Consider setting up Tomcat. A traditional setup may require provisioning a server, installing Java, downloading Tomcat and configuring it.

A suitable Docker image already contains the application and its required runtime. Pull the image, supply any required configuration and create a container.

![Traditional setup compared with using an image](diagrams/why-images.png)

## 5. Commands and hands-on practice

- [Docker command reference](commands.md) — image and container commands, flags, logs and inspection.
- [Hands-on practice](hands-on.md) — Docker Desktop, Tomcat and container lifecycle.
- [Interview questions](interview-questions.md)

Next: [Day 03 — Dockerfile](../Day-03-Dockerfile/).

References: [Docker Introduction & Architecture](https://docker77.hashnode.dev/docker-introduction-architecture) and [Mastering the Art of Creating Containers](https://docker77.hashnode.dev/mastering-the-art-of-creating-containers) by Shaik Mustafa.
