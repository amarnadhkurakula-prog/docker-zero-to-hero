# Day 02 — Practice

I installed Docker Desktop and started practicing commands on my Windows laptop.

Run in PowerShell:

```powershell
docker --version
docker info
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

## Additional practice from the trainer's blog review

Search Docker Hub and start a simple Nginx server:

```powershell
docker search nginx
docker pull nginx
docker run -d --name day02-nginx -p 127.0.0.1:1234:80 nginx
docker ps
docker logs day02-nginx
```

Open http://localhost:1234. A welcome page is the expected result if the port is available.

Now explore a Linux shell separately:

```powershell
docker run -itd --name day02-background ubuntu bash
docker exec -it day02-background bash
```

Inside the shell, type cat /etc/os-release and exit. This exits the additional shell, not the original background shell.

To try attach, use docker attach day02-background from PowerShell, then Ctrl+P followed by Ctrl+Q to detach from its interactive Bash session. Avoid Ctrl+C if you want to preserve the original process.

```powershell
docker stop day02-nginx day02-background
docker ps -a --filter status=exited
docker rm day02-nginx day02-background
```

If these container names or port are already used, choose another name or port. Leave downloaded images available for practice.

Add your own observations after practice; these extra exercises are proposed, not claimed as completed.
