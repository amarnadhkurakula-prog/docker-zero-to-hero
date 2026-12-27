FROM ubuntu
LABEL description="This is my first image"
LABEL maintainer="Amar"

# Local file instead of the unspecified URL in my notebook.
ADD add-example.txt /etc/docker-note.txt
WORKDIR /amar/devops
COPY . .

ARG COURSE=devops
ENV CLOUD=AWS
RUN echo "We are learning $COURSE with $CLOUD"
RUN touch app.py
RUN mkdir -p python
