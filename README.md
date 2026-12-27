# Docker Zero to Hero

Learning Docker from scratch — one day at a time.

Hi, I'm Amar. This repository documents my own notes, diagrams and exercises as I follow a Docker course. I want to understand the fundamentals well enough to explain them to another beginner, rather than memorise commands.

## My learning journey

| Day | What I studied | Notes | Interview revision | Blog |
| --- | --- | --- | --- | --- |
| 01 | Containerization, VMs, monolithic and microservices architecture | [Day 01](Day-01-Containerization/) | [Questions](Day-01-Containerization/interview-questions.md) | [Why do we need containerization?](blogs/Day-01-Why-Do-We-Need-Containerization.md) |
| 02 | Docker architecture, images, containers and basic commands | [Day 02](Day-02-Docker-Architecture/) | [Questions](Day-02-Docker-Architecture/interview-questions.md) | [Understanding Docker architecture](blogs/Day-02-Understanding-Docker-Architecture.md) |
| 03 | Dockerfile instructions, image building and practice | [Day 03](Day-03-Dockerfile/) | [Questions](Day-03-Dockerfile/interview-questions.md) | [My first Dockerfile](blogs/Day-03-My-First-Dockerfile.md) |
| 04 | RUN vs CMD, static frontend deployment with Apache and Nginx, Python Dockerfile | [Day 04](Day-04-Application-Deployment/) | [Questions](Day-04-Application-Deployment/interview-questions.md) | [From Dockerfile to running applications](blogs/Day-04-From-Dockerfile-to-Running-Applications.md) |

Day 01 also contains the trainer's cross-topic questions about Docker commands, which link to Day 02. The original lecture notes and the additional topics found in the trainer's articles are clearly connected. Day 04 includes actual redacted screenshots from three successful deployments: Apache, Nginx and the Python Flask Pocket application.

## How I learn

Watch → take notes → draw a concept → check the reading → practice → revise → publish.

Practice setup: Windows, Docker Desktop, WSL 2, PowerShell.

## Practical examples

- [Day 02 — Docker commands and basic containers](Day-02-Docker-Architecture/hands-on.md)
- [Day 03 — My original Ubuntu-based Dockerfile](Day-03-Dockerfile/hands-on.md)
- [Day 03 — A tiny Python web app for reference review](Day-03-Dockerfile/web-example/)
- [Day 04 — Deploying ShopNest and NovaConnect](Day-04-Application-Deployment/hands-on.md)
- [Day 04 — Python application lab (completed)](Day-04-Application-Deployment/python-hands-on.md)

## About the source material

I am following the Frontline Media Docker course. The explanations are written from my own learning perspective, and the diagrams were redrawn from my handwritten notes with technical clarifications. The reading additions are attributed below. The scripts and examples are practice material, not evidence that I have run every exercise successfully.

References: Shaik Mustafa's [Docker introduction](https://docker77.hashnode.dev/docker-introduction-architecture), [container creation](https://docker77.hashnode.dev/mastering-the-art-of-creating-containers) and [Dockerfiles](https://docker77.hashnode.dev/mastering-dockerfiles-your-ultimate-guide-to-container-image-creation) articles; [Docker documentation](https://docs.docker.com/).

## Updates and publishing

See [UPDATE-NOTES.md](UPDATE-NOTES.md) for the Day 01–04 coverage and changes. Blog Markdown uses local image links for GitHub. For publishing to an external blogging platform, upload the referenced PNG diagrams there and insert them into the posts. Review the drafts before publishing and replace expected results with actual observations only after practice.
