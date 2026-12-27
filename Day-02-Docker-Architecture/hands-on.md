# Day 02 — Practice

I installed Docker Desktop and started practicing commands on my Windows laptop.

Run in PowerShell:

```powershell
docker run hello-world
docker images
docker ps
docker ps -a
```

Hello-world prints a message and exits; the image remains.

## Tomcat example from my notes

```powershell
docker pull tomcat:10.1
docker run -d --name cont1 -p 127.0.0.1:8080:8080 tomcat:10.1
docker ps
docker logs cont1
docker inspect cont1
docker image inspect tomcat:10.1
docker exec -it cont1 bash
```

Inside the container, explore the filesystem and then run `exit`.

Open http://localhost:8080 to check that the browser can reach Tomcat. The official image may return a 404 if no ROOT application is deployed; check its startup logs.

Back in PowerShell:

```powershell
docker stop cont1
docker ps -a
docker start cont1
docker restart cont1
docker stop cont1
docker rm cont1
docker rmi tomcat:10.1
```

Use a different unused host port or container name if these are already taken. Removing the image requires that no remaining containers use it.

Expected observations: a stopped container is visible with docker ps -a, a removed container is no longer listed, and an image remains until removed separately.

Add your own observations after practice.
