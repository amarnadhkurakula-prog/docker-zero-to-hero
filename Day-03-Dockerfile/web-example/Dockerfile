FROM python:3.12-slim
LABEL maintainer="Amar" description="Docker learning web example"
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
ARG LESSON=Day03
ENV LESSON_NAME=${LESSON}
ENV PYTHONDONTWRITEBYTECODE=1
EXPOSE 5000
USER 10001:10001
ENTRYPOINT ["python"]
CMD ["app.py"]
