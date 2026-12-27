# Docker from Zero — Day 02: Understanding Docker Architecture

By Amar

In my first day, I understood why we package an application with its dependencies. Today I wanted to understand the tool that helps us do this: Docker.

Docker helps us create images, run them to create containers and store or share them using registries.

## Three parts of Docker architecture

![Docker architecture](../Day-02-Docker-Architecture/diagrams/docker-architecture.png)

The client is where I enter the command. The Docker host is where Docker Engine runs. The daemon receives the request and manages Docker objects. A registry is a place to store and share images.

For example, if I see an image name like `amar/paytm:bus`, I can understand amar as the namespace, paytm as the repository and bus as the tag.

Docker normally looks on Docker Hub for an unqualified image name. I also learned that teams can use a private registry, such as Amazon ECR or Azure ACR. A registry is the image storage service, and repositories within it group images by name.

## Why pull an image?

Suppose I want to run Tomcat or SonarQube. Earlier I might create an EC2 instance, install Java, download the software and configure everything.

With a suitable image, many of those dependencies are already packaged. I can pull the image and run a container, supplying any required configuration.

![Why images are useful](../Day-02-Docker-Architecture/diagrams/why-images.png)

## Understanding where a port goes

When I run an Nginx image, I can decide to open it on port 1234 of my laptop even though Nginx listens on port 80 in the container.

```powershell
docker run -d --name day02-nginx -p 127.0.0.1:1234:80 nginx
```

The first port belongs to my laptop, and the second to the container. The -d option keeps the service running in the background. If I just want a Linux shell for exploration, I can use docker run -it ubuntu bash. Those two options mean different things: interactive input and a terminal.

## My basic commands

I started practicing with Docker Desktop on Windows.

```powershell
docker images
docker pull tomcat:10.1
docker run -d --name cont1 -p 127.0.0.1:8080:8080 tomcat:10.1
docker ps
docker logs cont1
```

I also learned how to stop, start, restart and delete containers, inspect images and containers, and enter a running container.

Two handy checks are docker --version and docker info. I can search Docker Hub with docker search nginx, list even stopped containers with docker ps -a, or narrow the list using docker ps -a --filter status=exited.

One detail from my reference reading: attach connects me to the existing main process, while exec can open a separate shell. That matters when I want to inspect an application without stopping it. I keep native Linux installation and service commands in the reference notes because my practice is on Windows.

The full list is in my [command notes](../Day-02-Docker-Architecture/commands.md).

Today I understood how Docker connects the client, host and registry. Next, I will learn how to build my own image.

I can practise these with my [Day 02 interview questions](../Day-02-Docker-Architecture/interview-questions.md).

Learning references: Frontline Media Docker course; Shaik Mustafa's [Docker introduction](https://docker77.hashnode.dev/docker-introduction-architecture) and [container creation article](https://docker77.hashnode.dev/mastering-the-art-of-creating-containers); diagrams and examples from my own notes.
