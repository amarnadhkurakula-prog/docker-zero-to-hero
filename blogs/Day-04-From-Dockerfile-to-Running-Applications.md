# From Dockerfile to Running Applications

By Amar

RUN executes during image building, while CMD provides the default startup command for a container.

![RUN vs CMD](../Day-04-Application-Deployment/diagrams/run-vs-cmd.png)

A Python application uses RUN to install libraries and CMD to start app.py. In contrast, standard Apache and Nginx images already include a configured web server and its startup command.

## Three application examples

| Application | Base image | Browser port |
| --- | --- | --- |
| ShopNest | httpd | 1234 |
| NovaConnect | nginx | 1122 |
| Pocket | python | 8082 |

Each lab follows the same workflow: prepare the files, write a Dockerfile, build an image, start a container and verify it in a browser.

![Pocket application served by Python and Flask](../Day-04-Application-Deployment/screenshots/13-python-browser.png)

For the full explanations and reproducible steps, see [Day 04](../Day-04-Application-Deployment/) and the [three deployment labs](../Day-04-Application-Deployment/hands-on.md).
