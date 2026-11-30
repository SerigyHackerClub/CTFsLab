FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask==3.0.3
COPY app.py /app/
ENV FLAG="SERIGY{rede_fate_de759e}"
EXPOSE 8083
CMD ["python3", "/app/app.py"]
