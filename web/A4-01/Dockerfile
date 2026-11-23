FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn==22.0.0
COPY app.py .
RUN useradd -m ctf
USER ctf
ENV FLAG="SERIGY{robots_txt_de_elliot_9d6b53}"
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "2", "--threads", "8", "app:app"]
