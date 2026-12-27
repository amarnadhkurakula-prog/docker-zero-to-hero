# Docker from Zero — Day 02: Understanding Docker Architecture

By Amar

In my first day, I understood why we package an application with its dependencies. Today I wanted to understand the tool that helps us do this: Docker.

Docker helps us create images, run them to create containers and store or share them using registries.

## Three parts of Docker architecture

![Docker architecture](../Day-02-Docker-Architecture/diagrams/docker-architecture.png)

The client is where I enter the command. The Docker host is where Docker Engine runs. The daemon receives the request and manages Docker objects. A registry is a place to store and share images.

For example, if I see an image name like `amar/paytm:bus`, I can understand amar as the namespace, paytm as the repository and bus as the tag.

## Why pull an image?

Suppose I want to run Tomcat or SonarQube. Earlier I might create an EC2 instance, install Java, download the software and configure everything.

With a suitable image, many of those dependencies are already packaged. I can pull the image and run a container, supplying any required configuration.

![Why images are useful](../Day-02-Docker-Architecture/diagrams/why-images.png)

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

The full list is in my [command notes](../Day-02-Docker-Architecture/commands.md).

Today I understood how Docker connects the client, host and registry. Next, I will learn how to build my own image.

Learning reference: Frontline Media Docker course; my personal notes and diagrams, clarified for accuracy.
