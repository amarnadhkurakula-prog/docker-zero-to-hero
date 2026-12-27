# Day 04 — Hands-on: from source code to running containers

**Setup:** Windows with Docker Desktop running in Linux-container mode. Commands work in PowerShell or CMD. The screenshots come from my successful local practice; redactions only hide personal details.

## Lab A — ShopNest with Apache HTTP Server

### Step 1 — Prepare the application files

Create a folder for the e-commerce frontend and put the HTML, CSS and JavaScript inside it. I used AI-generated frontend code for ShopNest.

```text
ecommerce-app/
├── index.html
├── style.css
├── script.js
└── Dockerfile
```

The exact original ShopNest source was not available in the provided materials. The [Apache practice example](examples/apache-ecommerce/) is a smaller original sample for reproducing the deployment workflow. Its screen will look different from my evidence.

### Step 2 — Create Dockerfile

Save the file as `Dockerfile`, not Dockerfile.txt. My original Dockerfile used FROM, LABEL, MAINTAINER, EXPOSE and COPY.

![My original Apache Dockerfile (name redacted)](screenshots/07-apache-dockerfile.png)

The original screenshot uses a legacy MAINTAINER line and an informal LABEL. Here is the corrected runnable equivalent, with explicit label keys and values and targeted asset copying:

```dockerfile
FROM httpd
LABEL description="E-commerce frontend practice image"
LABEL maintainer="Docker learning project"
EXPOSE 80
COPY index.html style.css script.js /usr/local/apache2/htdocs/
```

Apache's document root is already present in the base image. A new WORKDIR is unnecessary here. The image normally starts Apache automatically; no additional CMD is required.

### Step 3 — Build the image

Open a terminal inside the project folder (or the included sample folder).

```powershell
docker build -t myapp .
docker images
```

The dot selects the current build context. Docker resolves the httpd base image, adds metadata and copies the frontend into the image. The image is tagged `myapp:latest` by default. I observed a successful build earlier; no separate Apache build screenshot was provided.

### Step 4 — Create and run the container

```powershell
docker run -itd --name e-com -p 1234:80 myapp
docker ps
```

This recreates the container naming and port mapping observed in the supplied screenshot. `-i` keeps STDIN open, `-t` allocates a pseudo-terminal, and `-d` runs detached. For this web server, `-d` alone is enough.

### Step 5 — Launch in the browser

Visit **http://localhost:1234**.

![ShopNest deployed successfully in my browser](screenshots/08-ecommerce-browser.png)

Host port 1234 forwards requests to port 80 inside the container. The original e-commerce frontend loaded successfully.

## Lab B — NovaConnect telecom frontend with Nginx

### Step 1 — Prepare a separate project folder

I created a second folder, e-com2, containing the telecom application. Its HTML, CSS and JavaScript are all present in my screenshot.

![My telecom project folder](screenshots/02-telecom-project-files.png)

The [included NovaConnect frontend](examples/nginx-telecom/) comes from the saved NovaConnect v2 project. Its published website imagery uses remote URLs and needs internet access for those assets.

### Step 2 — Write the minimal Dockerfile

My original version had only two instructions:

```dockerfile
FROM nginx
COPY . /usr/share/nginx/html
```

![My original two-instruction Nginx Dockerfile](screenshots/03-nginx-dockerfile.png)

FROM brings Nginx and its startup defaults; COPY places the application files in the web root. The original broad COPY may also publish the Dockerfile or other build-context files, so the included example keeps the same approach but copies only the three frontend files:

```dockerfile
FROM nginx
COPY index.html style.css script.js /usr/share/nginx/html/
```

### Step 3 — Build the telecom image

Open the terminal in the telecom project folder and run:

```powershell
docker build -t telecom .
```

![Actual successful telecom build](screenshots/04-telecom-build.png)

My Docker Desktop build finished successfully in approximately 15 seconds in this run. Docker pulled/resolved Nginx, copied the files and named the result telecom:latest. Timing can differ with network and caching.

**Mistake I encountered earlier:** I typed `docker build -t telecom` and Docker reported that the build command requires one argument. The solution was to add the final dot, which specifies the current directory as build context.

### Step 4 — Create and run the telecom container

```powershell
docker run -itd --name telecom -p 1122:80 telecom:latest
docker ps
```

![The telecom container and Apache container both running](screenshots/05-containers-running.png)

Observed output (IDs and temporary uptime omitted):

| Container | Image | Status | Published ports |
| --- | --- | --- | --- |
| telecom | telecom:latest | Up | 1122 → 80/tcp |
| e-com | myapp | Up | 1234 → 80/tcp |

### Step 5 — Open the application

Visit **http://localhost:1122**.

![My NovaConnect app served by Nginx](screenshots/06-telecom-browser.png)

I verified the telecom application opened correctly in the browser. Together with Lab A, this demonstrated that two containers can both listen on their own port 80, while the Docker host maps different external ports to them.

## Lab C — Verify and troubleshoot both containers

The following are additional verification commands for repeatable practice; their output was not supplied in the screenshots.

```powershell
docker images
docker ps
docker port e-com
docker port telecom
docker logs e-com
docker logs telecom
curl.exe -I http://localhost:1234
curl.exe -I http://localhost:1122
docker exec e-com ls -l /usr/local/apache2/htdocs/
docker exec telecom ls -l /usr/share/nginx/html/
```

Expected: both HTTP requests return a successful response and both directories contain the frontend files.

| Issue | Check or fix |
| --- | --- |
| Build command requires one argument | Add the build context: `docker build -t telecom .` |
| Cannot find Dockerfile | Open the terminal in the project directory; confirm filename and extension. |
| Container name already in use | Check `docker ps -a` and reuse or remove only the intended container. |
| Port already allocated | Pick an unused host port, e.g. 1123:80. |
| Default Nginx or Apache page appears | Check COPY source and correct document root; rebuild and recreate the container. |
| HTML loads without styling | Check CSS/JS path, filenames and case in the container. |
| Browser doesn't load | Check Docker Desktop, running state, logs and published port. |

For local-only testing, a more restrictive equivalent to the original commands is:

```powershell
docker run -d --name e-com -p 127.0.0.1:1234:80 myapp
docker run -d --name telecom -p 127.0.0.1:1122:80 telecom:latest
```

Use these instead of the previous run commands if creating fresh containers, not in addition to them with the same names. The original screenshots use broad host bindings (0.0.0.0 and IPv6); the loopback binding is preferred when access is only needed from this laptop.

### Step 6 — Stop and optionally remove the practice containers

Only after finishing verification:

```powershell
docker stop e-com telecom
docker rm e-com telecom
```

Images remain available for reuse. Rebuild the image and recreate its container if the frontend code changes. The container removal and additional checks are suggestions, not claimed completed actions.

## Lab D — Python application

The third lab is complete: [Python hands-on — Pocket](python-hands-on.md). It includes actual project files, Dockerfile, successful build, running container and browser evidence. Image: mobileimg:latest; container: mobile-store; host port: 8082; container port: 5000.
