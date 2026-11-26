package main

import (
	"embed"
	"encoding/json"
	"io/fs"
	"log"
	"net/http"
	"os"
	"strconv"
)

//go:embed static
var staticFiles embed.FS

type record struct {
	ID      int    `json:"id"`
	Name    string `json:"name"`
	OwnerID string `json:"owner_id"`
	Value   string `json:"value"`
}

var records = []record{
	{ID: 12, Name: "O incêndio da Roseland", OwnerID: "jane", Value: "Jane acredita que o padrão do incêndio aponta para um assassino que trabalha em série."},
	{ID: 15, Name: "A réplica de Red John", OwnerID: "jane", Value: "A vítima recebeu uma mensagem seguida pelo símbolo usado pelo criminoso procurado."},
	{ID: 1337, Name: "Arquivo confidencial do CBI", OwnerID: "cho", Value: "Relatório reservado do caso 17. Conteúdo: SERIGY{arquivos_do_cbi_2b8132}"},
}

func main() {
	staticRoot, err := fs.Sub(staticFiles, "static")
	if err != nil {
		log.Fatal(err)
	}

	mux := http.NewServeMux()
	mux.HandleFunc("GET /api/casos/{id}", getRecord)
	mux.HandleFunc("GET /api/records/{id}", getRecord)
	mux.HandleFunc("GET /caso", func(w http.ResponseWriter, r *http.Request) {
		page, err := staticFiles.ReadFile("static/index.html")
		if err != nil {
			http.Error(w, "pagina nao encontrada", http.StatusNotFound)
			return
		}
		w.Header().Set("Content-Type", "text/html; charset=utf-8")
		_, _ = w.Write(page)
	})
	mux.Handle("GET /", http.FileServer(http.FS(staticRoot)))

	addr := os.Getenv("APP_ADDR")
	if addr == "" {
		addr = "127.0.0.1:8080"
	}

	log.Printf("Laboratório IDOR disponível em %s", addr)
	log.Fatal(http.ListenAndServe(addr, mux))
}

func getRecord(w http.ResponseWriter, r *http.Request) {
	id, err := strconv.Atoi(r.PathValue("id"))
	if err != nil || id < 1 {
		writeJSON(w, http.StatusBadRequest, map[string]string{"error": "informe um ID numérico válido"})
		return
	}

	// Deliberately vulnerable: the lab identity is not checked against the owner.
	_ = r.Header.Get("X-Lab-User")
	for _, item := range records {
		if item.ID == id {
			writeJSON(w, http.StatusOK, item)
			return
		}
	}
	writeJSON(w, http.StatusNotFound, map[string]string{"error": "registro não encontrado"})
}

func writeJSON(w http.ResponseWriter, status int, value any) {
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	w.WriteHeader(status)
	if err := json.NewEncoder(w).Encode(value); err != nil {
		log.Printf("falha ao escrever resposta JSON: %v", err)
	}
}
