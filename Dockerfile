# Stage 1: Build
FROM python:3.12-slim as builder
WORKDIR /app
RUN pip install --user requests flask

# Stage 2: Final
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY app.py .
ENV PATH=/root/.local/bin:$PATH
CMD ["python", "app.py"]