# Day 03 — Interview Questions

The first four questions are course prompts; the rest provide revision for the Dockerfile module and optional reference reading. Read the [Dockerfile guide](README.md) and [example](example/Dockerfile).

## 1. What is a Dockerfile? (trainer)

A text file containing the instructions Docker uses to assemble an image. It allows the same application package to be built repeatedly.

## 2. What is the difference between COPY and ADD? (trainer)

COPY copies files and directories from the build context into the image. ADD also supports features such as downloading remote files and unpacking supported local tar archives. Use COPY for ordinary local files.

## 3. What is the difference between ENV and ARG? (trainer)

ARG defines a build-time variable. ENV sets a value that stays in the image configuration and is available to a container. Override ARG at build time using --build-arg and ENV at container creation using -e.

## 4. What is the command to build a Dockerfile? (trainer)

```powershell
docker build -t myimage:v1 .
```

Run this from the folder containing the Dockerfile. The result is an image; the dot is the build context.

## 5. What is the flow from code to container?

Clone the repository, write a Dockerfile, build an image, then run it to create a container.

## 6. What is FROM?

It declares the base image, for example FROM ubuntu or FROM python:3.12-slim.

## 7. What are LABEL and MAINTAINER?

LABEL records metadata. MAINTAINER is a deprecated way to record the author; LABEL maintainer is the modern replacement.

## 8. What is WORKDIR?

It sets the working path for subsequent instructions and the container's default working path.

## 9. What is RUN?

It executes a command while building the image, for example creating a directory or installing dependencies.

## 10. What is EXPOSE?

It documents a port expected to be used by the application. It does not publish it to the host by itself. Use docker run -p to publish a port.

## 11. How can a container be started from an image?

```powershell
docker run -itd --name cont2 myimage:v1 bash
```

This assumes the image exists and contains Bash.

## 12. What are CMD and ENTRYPOINT? (optional reference)

CMD sets the default command or arguments; ENTRYPOINT sets the main executable. With ENTRYPOINT ["python"] and CMD ["app.py"], the container normally executes python app.py. Arguments after the image name replace CMD; --entrypoint can override the entrypoint.

## 13. How does RUN differ from CMD?

RUN executes during image building. CMD is interpreted when the container starts, not during the build.

## 14. What is USER? (optional reference)

USER specifies the user used by later build commands and the default runtime process. A non-root user can be chosen when the app does not need root privileges.

## 15. How can the Dockerfile exercise be verified?

Enter the running container and use pwd to check the directory, ls to check files, and printenv to inspect runtime variables. For the optional web example, check the logs and browser response.

## 16. Can ENV be overridden while building the image? (optional reference)

An ENV instruction sets a value. A build-time ARG can be used to choose that value when the Dockerfile explicitly assigns it, such as ARG CLOUD=AWS followed by ENV CLOUD_NAME=${CLOUD}. Docker's --build-arg flag alone does not change an unrelated hardcoded ENV value.
