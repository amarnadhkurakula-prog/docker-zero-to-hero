# Day 04 — Command reference

Run each build command from its application folder.

| Application | Build image | Run container |
| --- | --- | --- |
| Apache | `docker build -t myapp .` | `docker run -itd --name e-com -p 1234:80 myapp` |
| Nginx | `docker build -t telecom .` | `docker run -itd --name telecom -p 1122:80 telecom:latest` |
| Python | `docker build -t mobileimg .` | `docker run -d --name mobile-store -p 8082:5000 mobileimg:latest` |

| Command | Purpose |
| --- | --- |
| `docker images` | List images |
| `docker ps` | List running containers |
| `docker ps -a` | List all containers |
| `docker logs mobile-store` | Read application logs |
| `docker stop mobile-store` | Stop the container |
| `docker rm mobile-store` | Remove the stopped container |

For local-only access, bind published ports to 127.0.0.1, for example `-p 127.0.0.1:8082:5000`.

[Hands-on guide](hands-on.md)
