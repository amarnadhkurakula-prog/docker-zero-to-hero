# Docker from Zero — Day 03: My First Dockerfile

By Amar

Until now I understood how to pull an image and run a container. Today I learned how to create an image myself.

## Where does the Dockerfile come in?

A developer writes code and pushes it to GitHub. We clone that code into a local folder. We create a Dockerfile inside the folder, build the image and run the image to create a container.

![Dockerfile workflow](../Day-03-Dockerfile/diagrams/dockerfile-to-container.png)

A Dockerfile is nothing but a set of instructions to build an image.

## Instructions I learned

FROM declares a base image. LABEL describes it. COPY and ADD copy files into the image. WORKDIR sets the working path. RUN executes commands during the build.

ARG is for build-time variables. ENV makes environment variables available in the running container, and their values can be overridden. EXPOSE documents the container port.

MAINTAINER was used for author information, but now a LABEL can be used instead.

## My first exercise

I used an Ubuntu base image and set my working directory to /amar/devops. I set a course variable using ARG and a cloud variable using ENV. I used RUN to print the values, create app.py and create a folder named python.

The Dockerfile is [here](../Day-03-Dockerfile/example/Dockerfile).

```powershell
docker build -t myimage:v1 .
docker run -itd --name cont2 myimage:v1 bash
docker exec -it cont2 bash
```

Inside the container I can verify the working directory, files, folders and environment variables using Linux commands.

I expect to see the ENV value but not the build-only ARG value. I can also override ARG when building and ENV when running the container.

The complete steps are in my [hands-on notes](../Day-03-Dockerfile/hands-on.md).

This is a simple exercise to understand each instruction rather than a complete application.

Learning reference: Frontline Media Docker course; my personal notes and diagrams, clarified for accuracy.
