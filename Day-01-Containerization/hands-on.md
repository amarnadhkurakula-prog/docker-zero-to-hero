# Day 01 - Hands-on Practice

Prerequisite: Docker Desktop should be running.

Run these commands in Windows PowerShell.

## Exercise 1 - Verify Docker

```powershell
docker --version
docker info
```

## Exercise 2 - Create your first container

```powershell
docker run hello-world
```

Expected result: Hello from Docker!

Docker downloads the image if it is missing, creates a
container, executes its program and stops the container.

## Exercise 3 - Inspect the image and container

```powershell
docker images
docker ps
docker ps -a
```

Observe the difference between an image and a stopped
container.

## Exercise 4 - Run an interactive Linux container

```powershell
docker run -it --name day01-ubuntu ubuntu bash
```

Inside the container:

```bash
pwd
ls
cat /etc/os-release
exit
```

You are accessing an isolated Linux user-space environment.

## Exercise 5 - Run a web server

```powershell
docker run -d --name day01-web -p 127.0.0.1:8080:80 nginx
```

Open http://localhost:8080 in your browser.

If port 8080 is occupied, use port 8081 instead.

```powershell
docker ps
docker logs day01-web
```

## Exercise 6 - Clean up the named practice containers

```powershell
docker stop day01-web
docker rm day01-web day01-ubuntu
```

The downloaded images remain available for future practice.
Stopping and deleting containers are different operations.

## Challenge

1. Why does hello-world stop immediately?
2. Can one image create multiple containers?
3. Does deleting a container delete its image?
4. What happens when you stop the web server?

Write your observations after completing each exercise.
