# Day 01 — Interview Questions

These are the ten questions my trainer shared for the first-day reading. Answers are my beginner-friendly revision notes. The Docker command questions also refer to [Day 02 commands](../Day-02-Docker-Architecture/commands.md), because I organized my course notes by the days I watched.

## 1. What is Docker?

Docker is a platform for packaging applications and their dependencies into images and running them as isolated containers. It helps us avoid setting up the same runtime manually on every compatible machine.

## 2. What is containerization?

Containerization is the process of packaging application code, runtime and required dependencies so the application can run consistently in a compatible environment. For example, package my Python code with Python and the libraries it needs.

## 3. What is the difference between a VM and a container?

| VM | Container |
| --- | --- |
| Has its own guest OS kernel | Shares the host OS kernel |
| Virtualizes hardware | Isolates application processes |
| Generally needs more resources | Generally lightweight and quicker to start |

A container can also run inside a VM.

## 4. What is a Docker image?

An image is a reusable, read-only package of application files, runtime, dependencies and configuration. It is used to create containers.

## 5. What is a container?

A container is an instance of an image, with an isolated process environment and a writable layer. When started, its configured process runs. A container may also be stopped.

## 6. What is the difference between a container and an image?

An image is the package or template. A container is an instance created from that image. One image can be used to create many containers; removing a container does not automatically remove its image.

## 7. What is the command to create a container?

```powershell
docker run -d --name myweb -p 127.0.0.1:1234:80 nginx
```

This creates and starts an Nginx container in the background. It maps host port 1234 to container port 80. Open http://localhost:1234. If the port or container name is in use, choose another one.

If we only want to create the container without starting it, the separate command is `docker create nginx`.

## 8. What is the command to pull images?

```powershell
docker pull nginx
```

It downloads the specified image from a registry to the local image store.

## 9. How do we see running containers?

```powershell
docker ps
```

To include stopped containers, use `docker ps -a`.

## 10. How do we check container logs?

```powershell
docker logs myweb
```

Use `docker logs -f myweb` to follow new log output. Press Ctrl+C to leave the log view without stopping the container.

## References

- [Trainer reading: Docker Introduction & Architecture](https://docker77.hashnode.dev/docker-introduction-architecture)
- [Trainer reading: Mastering the Art of Creating Containers](https://docker77.hashnode.dev/mastering-the-art-of-creating-containers)
- [Docker run reference](https://docs.docker.com/reference/cli/docker/container/run/)
