# Day 04 — RUN vs CMD and Deploying Applications

This module covers the difference between RUN and CMD, the Dockerfile instructions required for a Python application, and application deployment using Apache HTTP Server, Nginx and Python.

## 1. RUN vs CMD

![RUN during image build; CMD at container startup](diagrams/run-vs-cmd.png)

| RUN | CMD |
| --- | --- |
| Executes during the image build stage. | Defines the command to run by default when the container starts. |
| Example: install dependencies using `RUN pip install -r requirements.txt`. | Example: start an application using `CMD ["python", "app.py"]`. |

**A simple memory trick:** RUN prepares the application; CMD starts the application.

## 2. Understanding with a Python application

### Steps to run a Python application manually

1. Install Python software.
2. Obtain the application code.
3. Install the required libraries using `pip install -r requirements.txt`.
4. Start the application using `python app.py`.

The same steps can be represented using Dockerfile instructions.

![Four manual steps mapped to Dockerfile instructions](diagrams/python-dockerfile-mapping.png)

### Example Dockerfile

```dockerfile
FROM python
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY app.py ./
EXPOSE 5000
CMD ["python", "app.py"]
```

WORKDIR sets the directory inside the image. COPY transfers the files into that directory. EXPOSE documents the application's port. These are supporting Dockerfile instructions rather than additional manual application steps.

## 3. Application deployment

![Static website deployment workflow](diagrams/static-web-deployment.png)

| Aspect | Apache HTTP Server | Nginx | Python / Flask |
| --- | --- | --- | --- |
| Application | Static HTML/CSS/JS | Static HTML/CSS/JS | Python web app |
| Base image | `httpd` | `nginx` | `python` |
| Destination | `/usr/local/apache2/htdocs/` | `/usr/share/nginx/html/` | Application working directory |
| Container port | 80 | 80 | 5000 |

### Why do Apache and Nginx not need separate RUN or CMD instructions?

The standard Apache and Nginx base images already include the web server and its startup command. For a simple static website, choose the base image and copy the website files into its document root. The Python example installs its required libraries and specifies how to start the application.

## 4. Hands-on labs

Follow the [hands-on guide](hands-on.md) to prepare files, write Dockerfiles, build images, run containers and open the applications in a browser.

| Lab | Application | Guide |
| --- | --- | --- |
| A | Deploy an HTML e-commerce website using Apache HTTP Server | [ShopNest](hands-on.md#lab-a--deploy-an-html-website-using-apache) |
| B | Deploy an HTML telecom website using Nginx | [NovaConnect](hands-on.md#lab-b--deploy-an-html-website-using-nginx) |
| C | Deploy a Python application | [Pocket](python-hands-on.md) |

Each lab includes example source files, commands and deployment screenshots.

## Revision

- [Command cheat sheet](commands.md)
- [Interview questions](interview-questions.md)

References: [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), [httpd image](https://hub.docker.com/_/httpd), [nginx image](https://hub.docker.com/_/nginx), [Python image](https://hub.docker.com/_/python).
