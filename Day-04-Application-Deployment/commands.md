# Day 04 — Command cheat sheet

Run the build commands from each respective project directory.

| Command | Purpose |
| --- | --- |
| `docker build -t myapp .` | Build Apache frontend image |
| `docker build -t telecom .` | Build Nginx frontend image |
| `docker images` | List local images |
| `docker run -itd --name e-com -p 1234:80 myapp` | Launch Apache as practised |
| `docker run -itd --name telecom -p 1122:80 telecom:latest` | Launch Nginx as practised |
| `docker ps` | List running containers |
| `docker ps -a` | List all containers |
| `docker port telecom` | Inspect published port |
| `docker logs telecom` | Read server output |
| `docker exec telecom ls -l /usr/share/nginx/html/` | Check deployed files |
| `docker stop e-com telecom` | Stop the two practice containers |
| `docker rm e-com telecom` | Remove those stopped containers |

Local-only improvement: use `-p 127.0.0.1:1122:80` instead of `-p 1122:80` (same idea for port 1234).

### Python — actual completed practice

| Command | Purpose |
| --- | --- |
| `docker build -t mobileimg .` | Build Pocket Python image |
| `docker run -d --name mobile-store -p 8082:5000 mobileimg:latest` | Start Pocket as practised |
| `docker ps` | Verify command, status and port |
| `docker logs mobile-store` | Optional: read app logs |
| `docker port mobile-store` | Optional: inspect published port |
| `docker run --rm mobileimg:latest python --version` | Optional: verify CMD override |
| `docker stop mobile-store` | Optional: stop the practice container |
| `docker rm mobile-store` | Optional: remove the stopped container |

Browser: http://localhost:8082. For fresh local-only practice use `-p 127.0.0.1:8082:5000`.
