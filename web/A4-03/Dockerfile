FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn==22.0.0
COPY app.py .
RUN useradd -m ctf
USER ctf
ENV FLAG="SERIGY{plugin_da_fsociety_0bff79}"
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "2", "--threads", "8", "app:app"]
