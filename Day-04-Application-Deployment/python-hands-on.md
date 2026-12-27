# Day 04 — Hands-on: deploy Pocket using Python and Flask

**Status: Completed on my Windows laptop using Docker Desktop.** My build, container and browser screenshots are included below.

Unlike the earlier Apache and Nginx static websites, Pocket uses a Python application process to serve its frontend. The application is a mobile-friendly smartphone store with search, filters and a demo shopping bag. It runs as a web app in the browser, not as a native phone application.

## Step 1 — Prepare the application files

I created a separate folder called mobile-store and placed app.py, requirements.txt and Dockerfile inside it.

![Actual Pocket project files](screenshots/09-python-project-files.png)

The [Pocket project source](examples/python-app/) is included in this repository. Its HTML, CSS, JavaScript and Flask routes are contained in app.py. requirements.txt specifies Flask as the dependency.

## Step 2 — Create the Dockerfile

![My actual Python Dockerfile (working-directory name redacted)](screenshots/10-python-dockerfile.png)

The following reproduces my Dockerfile with only the personal portion of the working-directory path anonymized.

```dockerfile
FROM python
WORKDIR /learner/myfiles
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY app.py ./
EXPOSE 5000
CMD ["python", "app.py"]
```

| Instruction | Purpose |
| --- | --- |
| FROM python | Provides the Python runtime through the official base image. Without a tag, Docker uses latest. |
| WORKDIR | Creates/selects the application directory inside the image. |
| COPY requirements.txt ./ | Copies the dependency list into the working directory. |
| RUN pip install -r requirements.txt | Installs Flask and its dependencies while building the image. |
| COPY app.py ./ | Copies the actual application code after the dependency-install step. |
| EXPOSE 5000 | Documents the application's container listening port. |
| CMD ["python", "app.py"] | Sets the default startup command that runs the application. |

![Python application steps mapped to Dockerfile](diagrams/python-dockerfile-mapping.png)

The diagram illustrates the same mapping using an optional slim base image and generic working directory. My actual practice used the default Python image.

## Step 3 — Build the image

Open the terminal inside mobile-store and execute:

```powershell
docker build -t mobileimg .
```

![Actual successful Python image build](screenshots/11-python-build.png)

### My observations

- The build completed successfully: **117.5 seconds (10/10 FINISHED)**.
- Docker resolved and downloaded the Python base image.
- WORKDIR and COPY requirements.txt were processed.
- The RUN pip install step completed in approximately **6.4 seconds**.
- Docker copied app.py and exported the image as mobileimg:latest.
- Much of this first build was spent downloading the Python base image; future times can differ due to caching and network conditions.

This is the actual evidence for **RUN during image build**. CMD and EXPOSE set image configuration; they don't need to appear as standalone filesystem-changing build steps.

## Step 4 — Launch the container

I ran:

```powershell
docker run -d --name mobile-store -p 8082:5000 mobileimg:latest
docker ps
```

![Actual mobile-store container running](screenshots/12-python-container-running.png)

| Field | Observed value |
| --- | --- |
| Image | mobileimg:latest |
| Container | mobile-store |
| Command | python app.py |
| Status | Up |
| Published port | 8082 → 5000/tcp |

The running command is precisely the command from CMD in my Dockerfile. This is the evidence for **CMD at container startup**.

The application binds to 0.0.0.0:5000 inside the container. The port mapping forwards host port 8082 to container port 5000, so the browser uses port 8082, not 5000.

## Step 5 — Open Pocket in the browser

I opened **http://localhost:8082** and successfully viewed the smartphone storefront.

![Pocket running locally in my browser](screenshots/13-python-browser.png)

This is the completed deployment of a real Python-driven web frontend. I have browser evidence of the page loading; separate testing of every shopping-bag interaction is not documented.

## Step 6 — Additional verification and practice (optional)

The observed deployment is already successful. The commands below are useful follow-up checks, not claimed as captured results.

```powershell
docker logs mobile-store
docker port mobile-store
curl.exe -I http://localhost:8082
docker exec mobile-store python --version
docker exec mobile-store pip show Flask
docker run --rm mobileimg:latest python --version
```

The last command replaces the default CMD for a new temporary container with python --version. The installed runtime and dependencies remain available from the image without re-running the Dockerfile RUN instructions.

For fresh local-only practice, prefer binding the published port to loopback:

```powershell
docker run -d --name mobile-store -p 127.0.0.1:8082:5000 mobileimg:latest
```

Use this instead of the original run command if recreating the container. The original screenshot has a broader host binding. Flask's development server and fictional demo store are for learning, not production.

## Step 7 — Completion checklist

- [x] Prepare application files and Dockerfile.
- [x] Build the Python image successfully.
- [x] Run the container and verify CMD with docker ps.
- [x] Open Pocket in the browser.
- [x] Capture five actual screenshots.
- [ ] Optional: verify CMD override and inspect application logs.

After completing practice, stop and remove the container if it is no longer needed:

```powershell
docker stop mobile-store
docker rm mobile-store
```

The image remains available for reuse. Cleanup is an optional next step and was not shown in my screenshots.

**What I learned:** The Python base image supplies the runtime, RUN prepares the dependencies, and CMD starts the Python process. I can deploy a Python-powered application using the same build-and-run workflow I used for Apache and Nginx.
