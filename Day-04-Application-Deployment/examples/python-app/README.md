# Pocket — Python Flask smartphone store

This Flask application includes its source and requirements. The Dockerfile uses an anonymized working directory. This is a fictional, mobile-friendly storefront served over HTTP, not a native mobile app or real shop. Remote example photos require internet access in the browser.

Follow the [Python hands-on guide](../../python-hands-on.md) for the step-by-step commands and screenshots. For a new local-only deployment, from this directory:

```powershell
docker build -t mobileimg .
docker run -d --name mobile-store -p 127.0.0.1:8082:5000 mobileimg:latest
```

Open http://localhost:8082. The Flask development server is for local learning only. This Dockerfile intentionally follows the course's unpinned Python base image and dependency range. Pin tested versions or digests for reproducible production images.
