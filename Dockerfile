FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY modules/ modules/
COPY projects/src/ projects/src/
USER 10001:10001
CMD ["python", "-m", "projects.src.app", "--demo"]
