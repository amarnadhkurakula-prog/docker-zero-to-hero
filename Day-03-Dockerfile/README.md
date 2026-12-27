# Day 03 — Dockerfile

This module explains how to create a Docker image using a Dockerfile and introduces common Dockerfile instructions.

## 1. What is a Dockerfile?

A Dockerfile is a text file that contains instructions for building a Docker image.

For example, download application code from a repository, create a Dockerfile in the project folder, build an image and run a container.

![From code to Dockerfile, image and container](diagrams/dockerfile-to-container.png)

## 2. Dockerfile instructions

| Instruction | Purpose | Example |
| --- | --- | --- |
| FROM | Select a base image | `FROM ubuntu` |
| LABEL | Add image metadata | `LABEL description="Learning image"` |
| MAINTAINER | Older instruction for author information; use LABEL instead | `LABEL maintainer="Amar"` |
| COPY | Copy local files into the image | `COPY app.py /app/app.py` |
| ADD | Copy files; also supports remote URLs and supported local archive extraction | `ADD lesson.tar.gz /app/` |
| ARG | Define a build-time variable | `ARG COURSE=devops` |
| ENV | Set an environment variable | `ENV CLOUD=AWS` |
| WORKDIR | Set the working directory | `WORKDIR /app` |
| RUN | Execute a command during image build | `RUN mkdir -p python` |
| EXPOSE | Document a container port | `EXPOSE 5000` |

EXPOSE does not publish a port. Use `docker run -p` to map a host port to a container port.

### COPY vs ADD

COPY is used to copy local files. ADD has additional features such as downloading files from URLs and extracting supported local tar archives.

### ARG vs ENV

ARG is used during the image build. ENV defines an environment variable that is also available in a container created from the image.

## 3. Build and run an image

Open the [hands-on guide](hands-on.md) to create an Ubuntu-based Dockerfile, build an image and verify its instructions in a container.

- [Example Dockerfile](example/Dockerfile)
- [Interview questions](interview-questions.md)

## Optional reference reading

The linked Dockerfile article also introduces CMD (startup command), ENTRYPOINT (main executable) and USER (process user). A separate [optional web example](web-example/) is available for those topics. Day 04 covers RUN and CMD in more detail.

Next: [Day 04 — RUN vs CMD and application deployment](../Day-04-Application-Deployment/).

References: [Dockerfile article — Shaik Mustafa](https://docker77.hashnode.dev/mastering-dockerfiles-your-ultimate-guide-to-container-image-creation) and [Dockerfile reference](https://docs.docker.com/reference/dockerfile/).
