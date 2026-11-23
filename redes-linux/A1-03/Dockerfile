FROM python:3.12-slim
WORKDIR /app
COPY server.py .
RUN useradd -m ctf
USER ctf
ENV FLAG="SERIGY{grota_do_angico_942449}"
EXPOSE 8080 47831
CMD ["python", "-u", "server.py"]
