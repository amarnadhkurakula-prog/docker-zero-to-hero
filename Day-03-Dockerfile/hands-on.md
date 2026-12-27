# Day 03 — Build my first Docker image

## Step 1 — Create the Dockerfile

Open PowerShell in the example folder, which contains a file named Dockerfile (no .txt extension).

## Step 2 — Write the contents

See [Dockerfile](example/Dockerfile). It follows my notebook and demonstrates FROM, LABEL, ADD, WORKDIR, COPY, ARG, ENV and RUN.

I used a small local text file with ADD instead of an unspecified web URL. MAINTAINER is represented using LABEL. There is no running web application in this example, so EXPOSE is explained in the notes rather than added here.

## Step 3 — Build the image

From the example folder:

```powershell
docker build -t myimage:v1 .
docker images
docker image inspect myimage:v1
```

The dot means the current folder is the build context.

To change the build-time variable and view the build output:

```powershell
docker build --build-arg COURSE=Kubernetes --progress=plain -t myimage:v2 .
```

Expected build output: We are learning Kubernetes with AWS.

## Step 4 — Run the image and create a container

```powershell
docker run -itd --name cont2 myimage:v1 bash
docker exec -it cont2 bash
```

## Step 5 — Verify the Dockerfile instructions

Inside the container:

```bash
pwd
ls -l
cat /etc/docker-note.txt
printenv CLOUD
printenv COURSE
exit
```

Expected observations:

- The working directory is /amar/devops.
- Files copied from the build folder are present.
- app.py and python/ exist.
- The ADD practice file is present in /etc.
- CLOUD is AWS.
- COURSE is not automatically available at runtime.

On PowerShell, verify that ENV can be overridden:

```powershell
docker run --rm -e CLOUD=Azure myimage:v1 printenv CLOUD
```

Expected result: Azure.

When finished:

```powershell
docker stop cont2
docker rm cont2
```

These are expected outputs; I still need to confirm them through my practice.

## Optional follow-up: web application

The first exercise intentionally has no web server. To practise CMD, ENTRYPOINT, USER, EXPOSE and application dependencies together, follow the [separate web example](web-example/README.md). It includes application code, dependencies and its own Dockerfile.
