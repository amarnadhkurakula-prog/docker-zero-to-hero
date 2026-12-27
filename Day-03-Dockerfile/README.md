# Day 03 — Dockerfile

Today I learned why we need a Dockerfile and how to create our own image.

## 1. Why do we need a Dockerfile?

Suppose a developer writes application code and pushes it to GitHub. We clone the code into a local folder, write a Dockerfile in that folder, build the image, and run the image to create a container.

![From code to a Dockerfile, image and container](diagrams/dockerfile-to-container.png)

A Dockerfile is a text file containing a set of instructions used to build an image.

## 2. Dockerfile components from my notebook

| Instruction | My understanding |
| --- | --- |
| FROM | Declares the base image, for example Ubuntu or Python |
| LABEL | Adds description or other metadata about an image |
| MAINTAINER | Used to declare the author; deprecated in favor of LABEL |
| COPY | Copies files from the local build context into the image |
| ADD | Can copy local files and can also retrieve remote URLs or extract supported local archives |
| ARG | Passes variables during image build; can be overridden using --build-arg |
| ENV | Sets variables available during build and in the running container; runtime values can be overridden |
| WORKDIR | Sets the working directory for later instructions and the default container working directory |
| RUN | Executes a command during image build |
| EXPOSE | Documents the port the application expects to listen on; it does not publish the port |
| CMD | Sets the default command or default arguments at container startup |
| ENTRYPOINT | Sets the main executable that normally starts the container |
| USER | Chooses the user for subsequent build commands and the default user for the container process |

ARG is not automatically available in the running container. COPY and ADD operate while building the image, not only after the container is created. ENV remains in the image and can be overridden at runtime with docker run -e. To choose an ENV default at build time, use an ARG and explicitly assign it to the ENV instruction. Merely passing --build-arg for an undeclared ENV variable does not override it.

CMD, ENTRYPOINT and USER were additional instructions in the Day 03 reference blog; I have included them in this review, not claimed that I already practiced them.

## 3. Small examples for each instruction

| Instruction | Example |
| --- | --- |
| FROM | `FROM python:3.12-slim` (alternatively a Node or Ubuntu base) |
| LABEL | `LABEL description="My learning image"` |
| MAINTAINER | `LABEL maintainer="Amar"` is the modern alternative |
| COPY | `COPY app.py /app/app.py` |
| ADD | `ADD lesson.tar.gz /app/` (a supported local tar archive is extracted) |
| ARG | `ARG COURSE=devops` |
| ENV | `ENV CLOUD=AWS` |
| WORKDIR | `WORKDIR /amar/devops` |
| RUN | `RUN mkdir -p python` |
| EXPOSE | `EXPOSE 5000` |
| CMD | `CMD ["python", "app.py"]` |
| ENTRYPOINT | `ENTRYPOINT ["python"]` |
| USER | `USER 10001:10001` |

For ADD, a remote URL is also supported. An illustrative instruction is ADD https://example.com/lesson.txt /app/lesson.txt, but that example URL is not a provided working file. Prefer COPY for normal local files.

Docker processes instructions in order. Filesystem-changing instructions can add filesystem layers; metadata-only instructions do not necessarily add a new filesystem layer.

## 4. What I need to distinguish in interviews

### COPY vs ADD

COPY transfers local build-context files into the image. ADD can also fetch remote files and unpack supported local tar archives. Use COPY when those extra behaviors aren't needed.

### ARG vs ENV

An ARG controls the build. An ENV value becomes a default environment setting for the built image and a container created from it. A specific container can override that default.

### RUN vs CMD vs ENTRYPOINT

RUN executes as the image is built. CMD supplies the startup command or default arguments. With an exec-form ENTRYPOINT, CMD can provide the default arguments for its executable. Arguments after the image name in docker run replace CMD; --entrypoint can explicitly override ENTRYPOINT.

Example: ENTRYPOINT ["python"] with CMD ["app.py"] normally starts python app.py. Running the image with --version after its name passes --version to Python.

USER is useful when an application does not need root privileges. It chooses the user, not a security guarantee by itself.

## 5. Real-time example — Dockerfile to container

I wrote a simple Dockerfile using Ubuntu and variables for my course and cloud. I also created a file called app.py and a folder called python.

Read [the five-step practice](hands-on.md), and see the [example Dockerfile](example/Dockerfile).

## 6. Additional web application exercise

The reference blog uses a Python web application. I have a separate original [Docker learning web app](web-example/) as practice for dependencies, running the process, port publishing and a non-root user. It keeps the original Ubuntu exercise intact.

Interview revision: [Day 03 questions](interview-questions.md).

References: [Shaik Mustafa's Dockerfile article](https://docker77.hashnode.dev/mastering-dockerfiles-your-ultimate-guide-to-container-image-creation) and [official Dockerfile reference](https://docs.docker.com/reference/dockerfile/).
