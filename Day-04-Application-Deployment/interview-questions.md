# Day 04 — Interview Questions

Revision questions based on the concepts and three hands-on labs.

## 1. What is the difference between RUN and CMD?

RUN executes during the image build. CMD defines the default command to run when a container starts.

## 2. Give an example of RUN and CMD for a Python application.

`RUN pip install -r requirements.txt` installs the libraries. `CMD ["python", "app.py"]` starts the application.

## 3. What are the four manual steps to run a Python application?

Install Python, obtain the code, install the required libraries and run app.py.

## 4. Which base images are used in the three deployment labs?

Apache: httpd. Nginx: nginx. Python: python.

## 5. What is the default document root for Apache and Nginx?

Apache: /usr/local/apache2/htdocs/. Nginx: /usr/share/nginx/html/.

## 6. Why do Apache and Nginx not require a separate CMD in these Dockerfiles?

The base images already provide a command to start their web servers.

## 7. What is the purpose of EXPOSE?

It documents the container port. It does not publish a port to the host.

## 8. What does -p 1122:80 mean?

Host port 1122 forwards to port 80 inside the container.

## 9. Can two containers listen on port 80?

Yes. Publish each to a different host port, such as 1234:80 and 1122:80.

## 10. Why does docker build -t telecom need a final dot?

The dot specifies the current folder as the build context.

## 11. Why is LABEL used instead of MAINTAINER?

MAINTAINER is deprecated. LABEL can record author and description metadata.

## 12. How can the running container be verified?

Use docker ps and check the running status and port mapping, then open the mapped host port in a browser.

## 13. Why is the Python application accessible at localhost:8082?

The container listens on 5000 and the host publishes 8082 using -p 8082:5000.

## 14. How does the Python deployment differ from the static website deployments?

The Python application installs its required libraries and starts app.py. Apache and Nginx use their preinstalled web servers to serve HTML, CSS and JavaScript files.

See [Day 04](README.md) and [hands-on labs](hands-on.md).
