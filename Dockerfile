FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}

WORKDIR /app

COPY app.py .

# The app needs no package tools at runtime: remove them (smaller image, nothing for scanners or attackers)
RUN python -m pip uninstall --yes pip setuptools

USER 10001:10001

EXPOSE 8080

CMD ["python", "app.py"]