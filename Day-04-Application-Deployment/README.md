# Day 04 — RUN vs CMD and Deploying Applications

Today was my most practical class so far. I moved beyond writing Dockerfiles in theory and deployed three applications using Apache, Nginx and Python/Flask. I built the images, started the containers and opened each website in my browser using Docker Desktop on Windows.

## 1. RUN vs CMD — my memory trick

![RUN at build time, CMD as startup default](diagrams/run-vs-cmd.png)

| RUN | CMD |
| --- | --- |
| Executes while building an image with `docker build`. | Defines the default startup command or arguments for a container. |
| Used for installing dependencies, creating directories, compiling code, etc. | Used to start an application or provide default arguments to ENTRYPOINT. |
| Filesystem changes persist in the built image; cached steps may be reused. | Does not execute at build time; the resulting default is used when the container starts. |
| Multiple RUN instructions are valid. | Only the last CMD in a Dockerfile takes effect. |
| Example: `RUN pip install -r requirements.txt` | Example: `CMD ["python", "app.py"]` |

**Remember:** RUN prepares the application; CMD tells Docker what to start by default.

The Dockerfile instruction RUN is not the same as the CLI command `docker run`. The former executes while building; the latter creates and starts a container from an image.

## 2. Understanding with a Python application

To run a Python web application manually, I need Python, the application code, its dependencies, and a command to start the application. This is how those manual steps map to a Dockerfile.

![Manual Python steps mapped to Dockerfile instructions](diagrams/python-dockerfile-mapping.png)

```dockerfile
FROM python:3.12-slim
WORKDIR /myapp
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
```

- FROM brings the Python runtime.
- WORKDIR creates/selects the working directory for subsequent instructions and the default startup directory.
- COPY brings in requirements and code. Separating requirements lets Docker reuse the dependency-install layer when only application code changes.
- RUN installs packages into the image. We don't have to reinstall them each time a new container starts.
- EXPOSE records the expected listening port; it does not publish it.
- CMD starts the Python app by default when the container launches. The example Flask app binds to 0.0.0.0 inside the container so published-port requests can reach it.

I also completed the [Python hands-on lab](python-hands-on.md) using the Pocket smartphone store. The Dockerfile above is an illustrative variant; the actual lab used the default Python base image and an anonymized working directory in our documentation.

## 3. Deploying application code from scratch

![Both frontend deployment workflows](diagrams/static-web-deployment.png)

In this practice I generated HTML frontend code with AI tools and placed it in a project folder. A static website can be opened directly as a local file, but to serve it over HTTP from a container I need a web server. I used the official Apache HTTP Server and Nginx images, which already contain their web server and default startup behavior.

| Item | Apache HTTP Server | Nginx |
| --- | --- | --- |
| Project | ShopNest (e-commerce) | NovaConnect (telecom) |
| Base image | `httpd` | `nginx` |
| Default web root | `/usr/local/apache2/htdocs/` | `/usr/share/nginx/html/` |
| Image I built | `myapp:latest` | `telecom:latest` |
| Container name | `e-com` | `telecom` |
| Container port | 80 | 80 |
| Host port | 1234 | 1122 |
| Browser | http://localhost:1234 | http://localhost:1122 |
| Status | Completed; browser screenshot | Completed; build and browser screenshots |

### Why no separate RUN or CMD in these Dockerfiles?

The web server is already installed and configured in the base image. The inherited startup command (and entrypoint, where applicable) launches the server. All I need for a simple static site is to select the base image and copy the frontend files to its web root. WORKDIR, EXPOSE and LABEL are optional for this particular use, not exclusive to Python or Node.js.

## 4. What I actually deployed

### Apache — ShopNest

![My e-commerce frontend served at localhost:1234](screenshots/08-ecommerce-browser.png)

### Nginx — NovaConnect

![My telecom frontend served at localhost:1122](screenshots/06-telecom-browser.png)

Both were running at the same time, each with its own host port.

![Docker ps showing both running containers and port mappings](screenshots/05-containers-running.png)

Read the [complete step-by-step hands-on walkthrough](hands-on.md) for screenshots, commands, troubleshooting and verification.

### Python / Flask — Pocket

![My Pocket smartphone store served at localhost:8082](screenshots/13-python-browser.png)

I built mobileimg:latest and ran mobile-store with host port 8082 mapped to container port 5000. The actual build took 117.5 seconds and docker ps showed the startup command python app.py. [Full evidence and commands](python-hands-on.md).

| Application | Image | Container | Host → container port | Status |
| --- | --- | --- | --- | --- |
| ShopNest / Apache | myapp | e-com | 1234 → 80 | Completed |
| NovaConnect / Nginx | telecom:latest | telecom | 1122 → 80 | Completed |
| Pocket / Python Flask | mobileimg:latest | mobile-store | 8082 → 5000 | Completed |

Each deployment is supported by actual browser evidence; Apache and Nginx were shown running together, while Pocket was verified in a separate screenshot.

## 5. My handwritten class notes

![Day 04 notebook — RUN, CMD, Python and static web deployment](screenshots/01-handwritten-notes.png)

The original images are retained as redacted evidence. Personal name and local paths, unrelated editor tabs, browser profile icons and container IDs were hidden from the public copies. The notes and runnable Dockerfiles explain where recommended practice differs from my original commands.

## 6. Key takeaways

- RUN = build time; CMD = default startup behavior.
- A base image can supply a runtime, web server and startup defaults.
- COPY moves static frontend assets into the image during build.
- `docker build -t telecom .` needs the final dot for the build context.
- EXPOSE is documentation; `-p HOST:CONTAINER` publishes a port.
- Two containers can use port 80 internally and still have different host ports.
- Prefer descriptive LABEL metadata over the deprecated MAINTAINER instruction.
- Use explicit COPY paths for public content; don't send secrets or Dockerfiles into a web root.

## Revision and resources

- [Hands-on — Apache and Nginx](hands-on.md)
- [Completed Python practical](python-hands-on.md)
- [Quick commands](commands.md)
- [Interview questions](interview-questions.md)
- [Day 04 blog draft](../blogs/Day-04-From-Dockerfile-to-Running-Applications.md)

References: [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/), [Apache HTTP Server official image](https://hub.docker.com/_/httpd), [Nginx official image](https://hub.docker.com/_/nginx), [Python official image](https://hub.docker.com/_/python).
