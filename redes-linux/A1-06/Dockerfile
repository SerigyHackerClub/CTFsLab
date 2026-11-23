FROM python:3.12-slim
WORKDIR /app
COPY server.py .
RUN useradd -m lampiao
USER lampiao
ENV FRAG="FRAG-1:2a83cb4c31b5e5dc26764ad428c70d95" \
    FLAG="SERIGY{banner_de_lampiao_bb5dec}"
EXPOSE 2121 6200
CMD ["python", "-u", "server.py"]
