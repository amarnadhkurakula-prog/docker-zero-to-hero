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

## The differences I wanted to remember

COPY and ADD look similar. Both can place files into an image, but ADD has extra behavior, such as extracting supported local tar archives. For copying my project files, COPY is enough.

ARG is for the build; ENV supplies a value that a running container can see. If I want the build to select the ENV default, I can explicitly assign the ARG to ENV. I can still override the environment value when creating a new container.

While checking the reference article, I came across CMD, ENTRYPOINT and USER. RUN executes as part of building the image. CMD supplies startup defaults, ENTRYPOINT identifies the main executable, and USER chooses which user the process runs as. For example, ENTRYPOINT ["python"] with CMD ["app.py"] normally starts the Python script.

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

## From a blank file to a web app

The reference article uses a Python web app, so I prepared a second small exercise: a Flask application that returns a greeting and the current lesson name. It uses a Python base image, installs its dependency during build, copies app.py, sets a default environment value and declares port 5000.

The Dockerfile runs with a non-root numeric user and starts the script using ENTRYPOINT and CMD. I will use these commands from the web-example folder to practise:

```powershell
docker build -t docker-learning-web:v1 .
docker run -d --name day03-web -p 127.0.0.1:5000:5000 docker-learning-web:v1
docker logs day03-web
```

If it runs as expected, I can open localhost:5000 and see a JSON greeting. I can also verify a different lesson name using ARG and ENV. This is a planned extra local exercise, not a claim that I have already verified it.

[Full source code and instructions](../Day-03-Dockerfile/web-example/).

For revision: [Day 03 interview questions](../Day-03-Dockerfile/interview-questions.md).

Learning references: Frontline Media Docker course; [Shaik Mustafa's Dockerfile article](https://docker77.hashnode.dev/mastering-dockerfiles-your-ultimate-guide-to-container-image-creation) and the [official Dockerfile reference](https://docs.docker.com/reference/dockerfile/). The two practice examples are built around my learning notes and my own course-themed web app.
