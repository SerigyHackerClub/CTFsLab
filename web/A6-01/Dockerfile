FROM golang:1.27.3-alpine AS build

WORKDIR /src
COPY go.mod ./
COPY main.go ./
COPY static ./static
RUN CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o /muralha .

FROM scratch
COPY --from=build /muralha /muralha
USER 65532:65532
EXPOSE 8080
ENTRYPOINT ["/muralha"]
