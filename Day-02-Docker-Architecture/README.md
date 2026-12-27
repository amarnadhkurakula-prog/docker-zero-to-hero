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

For my Windows practice, PowerShell is the client and Docker Desktop supplies the Linux engine environment. The host may be a VM or physical machine. Docker Hub is the registry normally used for an unqualified image name; organisations can also use services such as Amazon ECR (Elastic Container Registry), Azure ACR (Azure Container Registry) or Google Artifact Registry. A repository within a registry groups versions or variants of an image.

When I type docker run, the client asks the daemon to create and start a container. If the requested image is not local, Docker normally downloads it from the registry first. The image is the reusable package; the resulting container runs its own process.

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

Interview revision: [Day 02 questions](interview-questions.md).

Next: [Day 03 — Dockerfile](../Day-03-Dockerfile/).

Reading references: [Docker Introduction & Architecture](https://docker77.hashnode.dev/docker-introduction-architecture) and [Mastering the Art of Creating Containers](https://docker77.hashnode.dev/mastering-the-art-of-creating-containers) by Shaik Mustafa, compared with my own course notes.
