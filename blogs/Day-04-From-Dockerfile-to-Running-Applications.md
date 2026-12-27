# Docker from Zero — Day 04: From Dockerfile to Running Applications

By Amar

Day 04 was my favorite class so far. Until now I was learning the components of Docker. Today I actually took frontend code, created images, launched containers and viewed the applications in my browser.

## RUN vs CMD: the difference I wanted to remember

![Build-time RUN and runtime CMD](../Day-04-Application-Deployment/diagrams/run-vs-cmd.png)

RUN prepares the application when Docker builds the image. CMD sets the default startup command or arguments. I understood this through a Python example: downloading dependencies with pip belongs in RUN, while starting the application belongs in CMD. That helped me remember the distinction without memorizing definitions.

## My first hands-on: Apache

I generated a static e-commerce frontend and put it in a project folder. I learned that the official httpd image already contains Apache and starts the web server by default. I only needed to copy the frontend files into /usr/local/apache2/htdocs/ and publish the port.

```powershell
docker build -t myapp .
docker run -itd --name e-com -p 1234:80 myapp
```

![ShopNest running in my browser](../Day-04-Application-Deployment/screenshots/08-ecommerce-browser.png)

Opening localhost:1234 and seeing ShopNest was the moment the Dockerfile stopped being just a set of instructions on paper.

## My second hands-on: Nginx

I generated another frontend, this time a telecom application called NovaConnect. Nginx exposes its static content from /usr/share/nginx/html/. My first Dockerfile for this lab had only FROM nginx and COPY. The base image already knew how to start Nginx.

I made a small mistake while building: I forgot the final dot in docker build. That dot is the current directory, the build context. After correcting it, I built and ran the image.

```powershell
docker build -t telecom .
docker run -itd --name telecom -p 1122:80 telecom:latest
docker ps
```

![My successful telecom build](../Day-04-Application-Deployment/screenshots/04-telecom-build.png)

![NovaConnect running on localhost:1122](../Day-04-Application-Deployment/screenshots/06-telecom-browser.png)

## What clicked for me

Both applications were running at once. Both web servers were using container port 80, yet I could access one on host port 1234 and another on host port 1122. EXPOSE alone does not publish a port; the -p mapping does.

![Both containers running simultaneously](../Day-04-Application-Deployment/screenshots/05-containers-running.png)

I also learned that MAINTAINER is deprecated, and modern Dockerfiles should use key-value LABEL metadata. For repeatable static hosting I now prefer copying only the required frontend files, instead of the entire directory into the public web root.

## My third hands-on: Python and Flask

After serving two static frontends, I deployed Pocket, a smartphone storefront powered by Python and Flask. Unlike the earlier Dockerfiles, this one needed to install a dependency and explicitly start the application: RUN pip install -r requirements.txt during build, and CMD ["python", "app.py"] at startup.

```powershell
docker build -t mobileimg .
docker run -d --name mobile-store -p 8082:5000 mobileimg:latest
docker ps
```

![Python image built successfully](../Day-04-Application-Deployment/screenshots/11-python-build.png)

My image took 117.5 seconds to build. The dependency-install step took about 6.4 seconds, and docker ps showed the running command python app.py.

![Pocket running with Flask](../Day-04-Application-Deployment/screenshots/13-python-browser.png)

I opened localhost:8082 and saw the mobile store. RUN and CMD finally made sense to me through actual evidence: the dependencies were installed when building the image, and the application itself started when running the container.

[Complete Python hands-on](../Day-04-Application-Deployment/python-hands-on.md).

Three projects, three images and three successful deployments. That's what made Day 04 my favorite class so far.

[Full Day 04 notes](../Day-04-Application-Deployment/) · [Step-by-step practical](../Day-04-Application-Deployment/hands-on.md) · [Interview revision](../Day-04-Application-Deployment/interview-questions.md).
