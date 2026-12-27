# Day 02 — Docker command notes

My practice shell is Windows PowerShell. Replace the example names with your own image or container names.

| Purpose | Command |
| --- | --- |
| List downloaded images | `docker images` |
| Pull an image | `docker pull tomcat:10.1` |
| Create and run a container | `docker run -d --name cont1 -p 127.0.0.1:8080:8080 tomcat:10.1` |
| List running containers | `docker ps` |
| List all containers | `docker ps -a` |
| Stop a container | `docker stop cont1` |
| Start a stopped container | `docker start cont1` |
| Restart a container | `docker restart cont1` |
| Stop multiple containers | `docker stop cont1 cont2` |
| Remove a stopped container | `docker rm cont1` |
| Force-remove a container | `docker rm -f cont1` |
| Remove an image | `docker rmi tomcat:10.1` |
| Remove unused images | `docker image prune -a` |
| Full container information | `docker inspect cont1` |
| Full image information | `docker image inspect tomcat:10.1` |
| Container logs | `docker logs cont1` |
| Follow logs | `docker logs -f cont1` |
| Enter a running container | `docker exec -it cont1 bash` |
| Exit the container shell | `exit` (or Ctrl+D) |
| Leave live logs | Ctrl+C |

The shell inside an image must have Bash for the Bash command to work.

## What the run command does

Docker checks whether the image is locally available. If not, Docker normally pulls it. It then creates and starts a container.

- `-d`: Run in the background.
- `--name`: Give the container a name.
- `-p`: Map a host port to a container port. In my local example, the port is bound to 127.0.0.1.

In my notebook I used a SonarQube example with host port 2222 and container port 9000. The command pattern is:

```powershell
docker run -d --name sonar -p 127.0.0.1:2222:9000 sonarqube
```

This illustrates port mapping; a fully working SonarQube installation may require more configuration.

## Bulk cleanup commands from my notes

Only execute these for disposable practice environments. They target all matching containers or images, not just this exercise.

```powershell
$running = docker ps -q
if ($running) { docker stop $running }

$stopped = docker ps -aq --filter status=exited
if ($stopped) { docker start $stopped }

# Remove all stopped containers.
docker container prune

# Or forcibly remove every container, including running ones.
$all = docker ps -aq
if ($all) { docker rm -f $all }

# Remove images after containers are removed.
docker image prune -a
```

These are separate command examples, not one script to run together. Removing containers can delete their writable data. Image prune removes unused images, not just dangling ones when -a is specified.
