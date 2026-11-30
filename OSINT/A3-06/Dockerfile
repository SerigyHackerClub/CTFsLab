FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn==22.0.0
COPY app.py .
RUN useradd -m ctf
USER ctf
ENV FLAG="SERIGY{padrao_de_trinity_7629c2}" \
    FRAG="FRAG-3:0000000000000000000000000000000"
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "2", "--threads", "8", "app:app"]
