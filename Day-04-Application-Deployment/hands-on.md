# Day 04 — Hands-on: Application Deployment

Build and run three applications using Docker.

**Prerequisites:** Docker Desktop running in Linux-container mode, a terminal, a text editor and a browser. Open the terminal in the relevant application folder before building its image.

## Lab A — Deploy an HTML website using Apache

### Step 1 — Prepare the application files

Create a folder for the e-commerce website containing `index.html`, `style.css` and `script.js`. Use the [provided HTML sample](examples/apache-ecommerce/) to reproduce the workflow, or supply your own frontend files.

```text
ecommerce-app/
├── index.html
├── style.css
├── script.js
└── Dockerfile
```

### Step 2 — Write the Dockerfile

```dockerfile
FROM httpd
LABEL description="E-commerce frontend practice image"
LABEL maintainer="Docker learning project"
EXPOSE 80
COPY index.html style.css script.js /usr/local/apache2/htdocs/
```

FROM selects Apache. COPY places the frontend files in Apache's document root. LABEL describes the image and EXPOSE documents port 80.

![Apache Dockerfile used in the deployment demonstration](screenshots/07-apache-dockerfile.png)

The screenshot shows the earlier MAINTAINER syntax; the runnable example above uses LABEL instead and copies only website files.

### Step 3 — Build the image

```powershell
docker build -t myapp .
docker images
```

The final dot specifies the current folder as the build context.

### Step 4 — Run the container

```powershell
docker run -itd --name e-com -p 1234:80 myapp
docker ps
```

Port 1234 on the host forwards to port 80 in the container. For a local-only deployment, use `-p 127.0.0.1:1234:80` instead.

### Step 5 — Open the application

Open **http://localhost:1234** in the browser.

![ShopNest deployment at localhost:1234](screenshots/08-ecommerce-browser.png)

This screenshot is from the deployed ShopNest frontend. The included practice code is a smaller sample and produces a different-looking page.

## Lab B — Deploy an HTML website using Nginx

### Step 1 — Prepare the application files

Create a separate folder with HTML, CSS and JavaScript files. Use the [NovaConnect frontend](examples/nginx-telecom/).

![Telecom project files](screenshots/02-telecom-project-files.png)

### Step 2 — Write the Dockerfile

```dockerfile
FROM nginx
COPY index.html style.css script.js /usr/share/nginx/html/
```

FROM selects Nginx. COPY places the website files in its default document root.

![Original two-instruction Nginx Dockerfile](screenshots/03-nginx-dockerfile.png)

The screenshot uses `COPY .`; the example above copies only the site's public files so the Dockerfile and unrelated files are not exposed.

### Step 3 — Build the image

```powershell
docker build -t telecom .
```

![Successful telecom image build](screenshots/04-telecom-build.png)

If Docker reports that the build command requires one argument, check whether the final dot is missing.

### Step 4 — Run the container

```powershell
docker run -itd --name telecom -p 1122:80 telecom:latest
docker ps
```

![Apache and Nginx containers running](screenshots/05-containers-running.png)

| Container | Image | Published ports |
| --- | --- | --- |
| e-com | myapp | 1234 → 80 |
| telecom | telecom:latest | 1122 → 80 |

Both containers use port 80 internally, but the host ports are different. For a local-only deployment, use `-p 127.0.0.1:1122:80` instead.

### Step 5 — Open the application

Open **http://localhost:1122** in the browser.

![NovaConnect deployment at localhost:1122](screenshots/06-telecom-browser.png)

The example uses remote images; browser internet access is needed to load them.

## Lab C — Deploy a Python application

Continue to the [Python hands-on guide](python-hands-on.md) to build and run the Pocket smartphone store using RUN and CMD.

## Troubleshooting and cleanup

| Issue | Solution |
| --- | --- |
| Build command requires one argument | Include the final dot in `docker build -t telecom .`. |
| Dockerfile not found | Open the terminal in the project folder and check the filename. |
| Container name or port already in use | Choose a different name or host port, or remove the intended old container. |
| Default web server page appears | Check the COPY instruction and document root; rebuild and recreate the container. |
| Page does not load | Check `docker ps`, the port mapping and `docker logs <container-name>`. |

After completing Labs A and B, stop and remove the containers if no longer needed:

```powershell
docker stop e-com telecom
docker rm e-com telecom
```

The images remain available for reuse.

Return to [Day 04](README.md).
