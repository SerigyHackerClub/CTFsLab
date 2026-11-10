FROM golang:1.27.3-alpine AS build

WORKDIR /src
COPY go.mod ./
COPY main.go main_test.go ./
COPY static ./static
RUN CGO_ENABLED=0 go build -trimpath -ldflags="-s -w" -o /idor-lab .

FROM scratch
COPY --from=build /idor-lab /idor-lab
USER 65532:65532
EXPOSE 8080
ENTRYPOINT ["/idor-lab"]
