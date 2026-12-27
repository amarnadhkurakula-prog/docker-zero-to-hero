# Lab C — Deploy a Python application

This lab deploys Pocket, a smartphone storefront built using Python and Flask. It runs as a web application in the browser.

## Step 1 — Prepare the application files

Use the [Pocket application source](examples/python-app/) or create a separate project folder with the following files.

```text
mobile-store/
├── app.py
├── requirements.txt
└── Dockerfile
```

![Pocket project files](screenshots/09-python-project-files.png)

- app.py: Python application code.
- requirements.txt: Required Python libraries, including Flask.
- Dockerfile: Instructions for building the image and starting the application.

## Step 2 — Write the Dockerfile

```dockerfile
FROM python
WORKDIR /learner/myfiles
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY app.py ./
EXPOSE 5000
CMD ["python", "app.py"]
```

![Python Dockerfile from the deployment demonstration](screenshots/10-python-dockerfile.png)

| Instruction | Purpose |
| --- | --- |
| FROM | Select the Python base image. |
| WORKDIR | Set the working directory. |
| COPY requirements.txt ./ | Copy the requirements file into the directory. |
| RUN pip install -r requirements.txt | Install the required libraries during the image build. |
| COPY app.py ./ | Copy the application code. |
| EXPOSE 5000 | Document the application port. |
| CMD ["python", "app.py"] | Start the application when the container runs. |

The working-directory path in the public example is anonymized.

## Step 3 — Build the image

Open a terminal inside the project folder.

```powershell
docker build -t mobileimg .
```

![Successful Python image build](screenshots/11-python-build.png)

The output shows the requirements installation using RUN and the creation of mobileimg:latest.

## Step 4 — Run the container

```powershell
docker run -d --name mobile-store -p 8082:5000 mobileimg:latest
docker ps
```

![Python container running](screenshots/12-python-container-running.png)

The running command is `python app.py`, as specified by CMD. Port 8082 on the host forwards to port 5000 in the container.

For a local-only deployment, use `-p 127.0.0.1:8082:5000` instead.

## Step 5 — Open the application

Open **http://localhost:8082**.

![Pocket application deployed in the browser](screenshots/13-python-browser.png)

The expected result is the Pocket storefront. The application is a fictional demo and its development server is intended for local practice. Remote example images require browser internet access.

## Cleanup

To stop and remove the practice container after the exercise:

```powershell
docker stop mobile-store
docker rm mobile-store
```

## Key point

RUN installs the dependencies during the image build. CMD starts the Python application when the container runs.

Return to the [hands-on guide](hands-on.md) or [Day 04 concepts](README.md).
