FROM golang:1.27-bookworm AS builder

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libsqlite3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY go.mod go.sum ./

# Define o proxy com fallback para conexão direta em caso de erro HTTP/2
ENV GOPROXY=https://proxy.golang.org,direct
RUN go mod download

COPY . .

ENV CGO_ENABLED=1
RUN go build -o /app/main .

FROM debian:bookworm-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libsqlite3-0 \
    ca-certificates \
    wget \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /app/main /app/main
RUN chmod +x /app/main

EXPOSE 5500

CMD ["./main"]
