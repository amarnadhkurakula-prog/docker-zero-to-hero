# NovaConnect v2 practice source

Static HTML, CSS and JavaScript for the NovaConnect telecom website. The Dockerfile copies only public frontend files. From this directory:

```powershell
docker build -t telecom .
docker run -d --name telecom -p 127.0.0.1:1122:80 telecom:latest
```

Open http://localhost:1122. Remote images require network access; forms and pricing are frontend demonstration features, not real telecom services.
