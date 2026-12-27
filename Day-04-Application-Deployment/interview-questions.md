# Day 04 — Interview questions and answers

These are self-practice questions derived from the class and hands-on work, not a separately supplied trainer question list.

1. **What is the difference between RUN and CMD?**  
   RUN executes during image build; CMD supplies the default startup command or arguments at container startup.

2. **Why use RUN for pip install and CMD for python app.py?**  
   Install dependencies once while assembling the image. Start the long-running application process when a container launches.

3. **Can I have multiple RUN or CMD instructions?**  
   Yes, but only the last CMD takes effect. Multiple RUN instructions may execute in sequence during build, subject to cache reuse.

4. **What happens if I provide a command after the image name in docker run?**  
   It replaces CMD; if an ENTRYPOINT exists, the supplied command or arguments are passed according to the ENTRYPOINT form.

5. **Why did the Apache and Nginx Dockerfiles not need a CMD?**  
   The base images already provide startup defaults to launch their web servers.

6. **What are the default document roots used here?**  
   Apache: /usr/local/apache2/htdocs/. Nginx: /usr/share/nginx/html/ for the standard official images.

7. **Does EXPOSE 80 publish port 80 on the host?**  
   No. It documents the expected container port. Use -p to publish it.

8. **Explain -p 1122:80.**  
   Requests to host port 1122 are forwarded to container port 80.

9. **Can two containers listen on port 80?**  
   Yes. Each normally has its own networking namespace. Map different host ports if they need to be reached from the host.

10. **Why does docker build -t telecom need a dot at the end?**  
    The final dot selects the current directory as build context. A build needs a context argument.

11. **Why is LABEL preferred over MAINTAINER?**  
    MAINTAINER is deprecated. LABEL allows structured key-value metadata.

12. **Why avoid COPY . into a public document root?**  
    It can make otherwise private or irrelevant files publicly available. Explicitly copy intended web assets and use .dockerignore for excluded build-context files.

13. **How would you deploy a new version of your static frontend?**  
    Update the code, rebuild with an appropriate tag, then replace the old container with one created from the new image.

14. **How would you debug a container whose webpage isn't reachable?**  
    Check container status, logs, port binding, correct server listening port and document root. Check for port conflicts.

15. **Is Nginx or Apache required to serve every application?**  
    No. A static frontend needs an HTTP server for HTTP access; Python or Node applications may start their own server. Production architectures can use a reverse proxy as appropriate.

16. **Why copy requirements.txt before the rest of the Python code?**  
    It allows Docker to reuse the dependency-install cache if only the application code changes.


17. **How did your Pocket Flask app differ from Apache and Nginx?**  
    Flask ran a Python application process that generated and served web content. Apache and Nginx served the prebuilt static frontend files in their document roots.

18. **How did you verify RUN and CMD with a real application?**  
    The mobileimg build log showed RUN pip install -r requirements.txt executed during building, while docker ps showed python app.py running in the mobile-store container. The page loaded at localhost:8082.

19. **Why was the browser URL localhost:8082 rather than localhost:5000?**  
    The host port was 8082 and it forwarded to the Flask application listening on container port 5000.
