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

ARG is not automatically available in the running container. COPY and ADD operate while building the image, not only after the container is created.

## 3. Real-time example — Dockerfile to container

I wrote a simple Dockerfile using Ubuntu and variables for my course and cloud. I also created a file called app.py and a folder called python.

Read [the five-step practice](hands-on.md), and see the [example Dockerfile](example/Dockerfile).
