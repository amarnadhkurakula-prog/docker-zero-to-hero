# Days 01–03 — Consolidated update

This update retains my three-day structure and adds the topics found while reviewing the course's three articles, trainer notes and interview prompts. It includes no future-day placeholders.

## What's retained

- My seven notebook-based PNG diagrams and existing file paths.
- Day 01 VM, Python dependency, Paytm/Swiggy illustrative architecture and VM comparison examples.
- Day 02 architecture, image naming, Tomcat and SonarQube examples and safe PowerShell cleanup.
- Day 03 original Ubuntu exercise (ARG, ENV, ADD, COPY, RUN, WORKDIR, LABEL).
- Three blog drafts written from my beginner perspective and linked to the relevant diagrams.

## What's new or updated

| Day | Additions | Interview revision |
| --- | --- | --- |
| 01 | Principle-level Docker benefits, image read-only/container distinction, brief alternative technology names and references | All 10 trainer questions retained, including command questions that link to Day 02 |
| 02 | Registry examples, version/info/search, -i/-t/-d, attach vs exec, Linux distribution check, exited filter, port examples, native Linux service reference, safe cleanup, Nginx and Ubuntu practice | Trainer's two prompts first, then related self-practice questions |
| 03 | All 13 Dockerfile instructions named in the trainer article, short examples, RUN/CMD/ENTRYPOINT comparison, ARG/ENV clarification, original Flask learning app and separate build/run guide | Trainer's four questions first, plus related self-practice questions |

## Technical clarifications

- An image is not a running application, and a container can exist while stopped.
- Containers share the host OS kernel, not a complete dedicated guest OS.
- A Docker run creates and starts a container; a separate docker create only creates it.
- Docker logs reads captured output; detached mode is not required to retrieve it.
- Attach connects to the existing process, and exec starts another process.
- The exited filter uses status=exited, not state=exited.
- Bulk cleanup is scoped or explicitly warned; force-removal is not the normal default.
- Native Linux installation is distribution-specific; the older yum command is reference context, not a universal instruction for Windows or Linux.
- COPY and ADD act during image building; local tar extraction is an ADD capability.
- ENV can be overridden at container creation and can be driven by an explicit build ARG.
- EXPOSE documents a port; -p publishes it.
- MAINTAINER is deprecated; LABEL is preferred.
- ENTRYPOINT can be overridden explicitly, and CMD can provide default arguments to it.
- USER changes the process user. Not every Dockerfile instruction adds a filesystem layer.

## Status

The reading topics are consolidated. The additional Nginx/Ubuntu and Python web exercises are proposed practice. They have not been claimed as tested on my laptop.

The seven diagram image files are unchanged. Relative Markdown links are intended for GitHub. To publish the blogs to a different platform, upload those PNGs there and insert them in the posts.

The reference material is credited in the day notes and blog drafts. These explanations are not copied trainer articles, and the example company architectures are hypothetical learning examples.

## Day 04 — Application deployment (added)

- New Day-04-Application-Deployment directory, including notes, hands-on, commands, and interview revision.
- Three new concept diagrams and thirteen original redacted notebook/screenshots across all three deployments.
- Added Apache ShopNest lab, using a clearly marked smaller reproduction sample; original ShopNest frontend source is unavailable.
- Added Nginx NovaConnect lab with source recovered from the previously saved v2 project.
- Confirmed actual browser evidence for both websites and Docker ps evidence for both containers; telecom build screenshot demonstrates successful completion.
- Completed Python Flask Pocket lab with five actual screenshots, recovered Pocket source, and observed image build and container startup. The image was mobileimg:latest; the application loaded on localhost:8082.
- Added Day 04 blog draft and updated the repository index.

Earlier Days 01–03 files are retained. The Apache and Nginx Dockerfiles in the examples explicitly copy only frontend assets and Apache uses modern LABEL metadata. The notes preserve the actual original instructions as evidence and distinguish recommended changes.
