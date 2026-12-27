# Building a Docker Image Using a Dockerfile

By Amar

A Dockerfile contains instructions for building a Docker image. It makes the process of preparing an application repeatable.

![Dockerfile workflow](../Day-03-Dockerfile/diagrams/dockerfile-to-container.png)

Common instructions include FROM to select a base image, WORKDIR to set a directory, COPY to include application files and RUN to execute commands during the build.

For example, create an image from the [Ubuntu practice Dockerfile](../Day-03-Dockerfile/example/Dockerfile):

```powershell
docker build -t myimage:v1 .
docker run -itd --name cont2 myimage:v1 bash
docker exec -it cont2 bash
```

The dot represents the current folder as the build context. Enter the container to check the files and environment variables.

For the full explanation of Dockerfile instructions, see [Day 03](../Day-03-Dockerfile/) and the [hands-on guide](../Day-03-Dockerfile/hands-on.md).

Reference: [Mastering Dockerfiles — Shaik Mustafa](https://docker77.hashnode.dev/mastering-dockerfiles-your-ultimate-guide-to-container-image-creation).
