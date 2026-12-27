# Day 02 — Docker command notes

My practice shell is Windows PowerShell. Replace the example names with your own image or container names.

| Purpose | Command |
| --- | --- |
| Check client version | `docker --version` |
| Check Docker Engine and system information | `docker info` |
| Search Docker Hub | `docker search nginx` |
| List downloaded images | `docker images` |
| Pull an image | `docker pull tomcat:10.1` |
| Create and run a container | `docker run -d --name cont1 -p 127.0.0.1:8080:8080 tomcat:10.1` |
| List running containers | `docker ps` |
| List all containers | `docker ps -a` |
| List only exited containers | `docker ps -a --filter status=exited` |
| List only exited container IDs | `docker ps -aq --filter status=exited` |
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
| Enter a running container with a new Bash process | `docker exec -it cont1 bash` |
| Connect to an existing main process | `docker attach cont1` |
| Check the Linux distribution (inside a shell) | `cat /etc/os-release` |
| Exit the container shell | `exit` (or Ctrl+D) |
| Leave live logs | Ctrl+C |

The shell inside an image must have Bash for the Bash command to work.

## What the run command does

Docker checks whether the image is locally available. If not, Docker normally pulls it. It then creates and starts a container.

- `-i`: Keep standard input open.
- `-t`: Allocate a pseudo-terminal.
- `-it`: Combine interactive input with a terminal.
- `-d`: Run in the background. This is not required to read logs.
- `-itd`: Keep input and terminal available while the container starts in the background.
- `--name`: Give the container a name.
- `-p`: Map a host port to a container port. In my local example, the port is bound to 127.0.0.1.

In my notebook I used a SonarQube example with host port 2222 and container port 9000. The command pattern is:

```powershell
docker run -d --name sonar -p 127.0.0.1:2222:9000 sonarqube
```

This illustrates port mapping; a fully working SonarQube installation may require more configuration.

## How do I choose the flags?

| What I want | Example |
| --- | --- |
| Run a web server in the background | `docker run -d --name day02-nginx -p 127.0.0.1:1234:80 nginx` |
| Explore Ubuntu interactively | `docker run -it --name day02-shell ubuntu bash` |
| Keep an interactive shell running in the background | `docker run -itd --name day02-background ubuntu bash` |
| Execute one short program and exit | `docker run hello-world` |

The host port must be available. The container port must match the application. Some typical container ports from my reading are:

| Image/application | Common internal port |
| --- | ---: |
| Nginx / Apache HTTP Server (httpd) | 80 |
| Jenkins / Tomcat | 8080 |
| Nexus Repository | 8081 |
| SonarQube | 9000 |

These are examples, not universal settings for every image or deployment.

## Attach vs exec

Attach connects to the process that already runs inside the container. Exec starts an additional process, such as Bash. To explore a running web server, I normally use exec and then exit the new shell. With an interactive terminal started using -it, Ctrl+P followed by Ctrl+Q usually detaches without stopping the main process. Ctrl+C in an attach session can signal or stop the main process. For logs, I prefer docker logs.

## Linux installation and service commands (reference review)

I practice on Windows Docker Desktop, so I do not need these commands on my laptop. The trainer's older Linux example uses yum install docker -y; package names and repositories depend on the distribution. For a supported RHEL system, follow the [official Docker installation instructions](https://docs.docker.com/engine/install/rhel/) rather than copying that older command blindly.

After Docker Engine is installed on a systemd Linux host:

```bash
sudo systemctl start docker
sudo systemctl status docker
```

On installations with the service wrapper, sudo service docker start and sudo service docker status are alternatives. They manage the native Linux daemon, not Docker Desktop.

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

For a completely disposable Docker environment, the combination of removing the intended containers and pruning unused images covers the trainer's remove-all-images exercise without force-removing images still in use. I avoid force-cleanup commands in shared or production environments.

References: [trainer container creation article](https://docker77.hashnode.dev/mastering-the-art-of-creating-containers) and [Docker run reference](https://docs.docker.com/reference/cli/docker/container/run/).
