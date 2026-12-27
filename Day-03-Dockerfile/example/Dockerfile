FROM ubuntu
LABEL description="Dockerfile practice image"
LABEL maintainer="Amar"

# Add a local text file.
ADD add-example.txt /etc/docker-note.txt
WORKDIR /amar/devops
COPY . .

ARG COURSE=devops
ENV CLOUD=AWS
RUN echo "We are learning $COURSE with $CLOUD"
RUN touch app.py
RUN mkdir -p python
