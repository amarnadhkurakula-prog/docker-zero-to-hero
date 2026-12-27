# Pocket — Python Flask smartphone store

The application source and requirements are recovered from the saved Pocket Python Mobile App project. The Dockerfile follows the successful Day 04 exercise, using an anonymized working directory. This is a fictional, mobile-friendly storefront served over HTTP, not a native mobile app or real shop. Remote example photos require internet access in the browser.

Follow the [completed Python hands-on guide](../../python-hands-on.md) for the actual commands, evidence and explanations. For a new local-only deployment, from this directory:

```powershell
docker build -t mobileimg .
docker run -d --name mobile-store -p 127.0.0.1:8082:5000 mobileimg:latest
```

Open http://localhost:8082. The Flask development server is for local learning only. This Dockerfile intentionally follows the course's unpinned Python base image and dependency range. Pin tested versions or digests for reproducible production images.
