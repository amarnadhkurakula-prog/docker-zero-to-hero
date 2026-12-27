# Day 02 — Interview Questions

The first two questions/prompts came from my trainer. The remaining questions are my own revision prompts based on the same Day 02 topics. See [architecture notes](README.md) and [commands](commands.md).

## 1. Explain Docker architecture (trainer)

Docker has three main parts: the client, the host and the registry. I enter a command in the client; the client asks the daemon on the Docker host to perform it. The daemon manages the images and containers. The registry stores images that can be pulled to the host.

![Docker architecture](diagrams/docker-architecture.png)

## 2. Refer all Docker commands (trainer)

Review my [full command reference](commands.md) and [hands-on practice](hands-on.md). It covers verification, image search/pull/list/remove, container creation/list/start/stop/restart/remove, inspection, logs, shell access, filtering and cleanup.

Try to explain and demonstrate each using the correct command rather than memorising it.

## 3. What is the Docker client?

It is the interface through which I send commands like docker pull and docker run to Docker Engine.

## 4. What is a Docker host?

It is the machine or environment running Docker Engine, for example a VM or a Docker Desktop Linux backend on my Windows laptop.

## 5. What is the Docker daemon?

It receives Docker API requests and manages objects such as containers, images, networks and volumes.

## 6. What is a Docker registry?

A service that stores and distributes images, such as Docker Hub. An image repository groups versions of an image, typically identified by tags.

## 7. What does amar/paytm:bus mean?

amar is the example namespace, paytm is the repository and bus is the tag. This is an illustrative name, not an existing repository claim.

## 8. Why do we need Docker images?

A suitable image already packages the runtime and application dependencies. For example, a Tomcat image can already include Java and Tomcat, avoiding a separate manual installation for every container.

## 9. What happens when we execute docker run?

Docker creates and starts a new container from an image. If the image is missing locally, Docker usually pulls it first.

## 10. What do -d, --name and -p mean?

-d runs the container in the background, --name specifies its name and -p publishes a container port to a host port.

For example, `docker run -d --name cont1 -p 127.0.0.1:8080:8080 tomcat:10.1`.

## 11. What is the difference between docker start and docker run?

docker start starts an existing stopped container. docker run creates and starts a new container.

## 12. How do we enter a running container?

```powershell
docker exec -it cont1 bash
```

This starts a new Bash process in a running container if Bash is installed. Use exit to leave that shell.

## 13. How do we inspect a container or image?

Use `docker inspect cont1` for a container and `docker image inspect tomcat:10.1` for an image.

## 14. What is the difference between docker stop and docker rm?

docker stop stops a running container. docker rm removes a stopped container; its image is not automatically deleted.

## 15. What is the difference between -it and -d?

-it keeps interactive input and allocates a terminal; -d detaches the process from the terminal so the container runs in the background. They can be combined, but are not required for every service.

## 16. What is the difference between docker attach and docker exec?

Attach connects to the existing main process. Exec starts a different process in the container, such as a new shell.

## 17. How do we list only exited containers?

Use docker ps -a --filter status=exited.

## 18. What does the port mapping 1234:80 mean?

The host port is 1234 and the container port is 80. For local practice use -p 127.0.0.1:1234:80.
