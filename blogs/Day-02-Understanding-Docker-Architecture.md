# Understanding Docker Architecture

By Amar

Docker provides a way to create images, run containers and distribute images using registries.

![Docker architecture](../Day-02-Docker-Architecture/diagrams/docker-architecture.png)

The client sends commands to the daemon on the Docker host. The daemon manages images and containers. The registry stores and distributes images.

## Why use an image?

A Tomcat image can package Tomcat and its Java runtime, avoiding a separate manual installation for each container.

![Image-based setup](../Day-02-Docker-Architecture/diagrams/why-images.png)

## Example: run Nginx

```powershell
docker run -d --name day02-nginx -p 127.0.0.1:1234:80 nginx
docker ps
```

Open http://localhost:1234. The first port belongs to the host; the second belongs to the container.

Explore the [architecture module](../Day-02-Docker-Architecture/), [command reference](../Day-02-Docker-Architecture/commands.md) and [hands-on practice](../Day-02-Docker-Architecture/hands-on.md).

References: [Docker Introduction & Architecture](https://docker77.hashnode.dev/docker-introduction-architecture) and [Mastering the Art of Creating Containers](https://docker77.hashnode.dev/mastering-the-art-of-creating-containers) by Shaik Mustafa.
