FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn==22.0.0
COPY app.py .
COPY templates templates
RUN useradd -m ctf && chown -R ctf /app
USER ctf
ENV FLAG="SERIGY{pilula_vermelha_59d3b4}"
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "2", "--threads", "8", "app:app"]
