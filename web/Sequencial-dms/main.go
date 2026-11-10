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
	{ID: 1001, Name: "Rebellion", OwnerID: "dante", Value: "A espada de duas mãos herdada de Sparda, equilibrada para golpes rápidos e precisos."},
	{ID: 1002, Name: "Ebony & Ivory", OwnerID: "dante", Value: "Um par de pistolas gêmeas, leves e rápidas, para manter pressão à distância."},
	{ID: 1003, Name: "Cerberus", OwnerID: "dante", Value: "Um nunchaku tríplice de gelo, ágil e versátil, ótimo para combos em área."},
	{ID: 1004, Name: "Agni & Rudra", OwnerID: "dante", Value: "Espadas gêmeas de fogo e vento, que alternam entre ataques flamejantes e golpes giratórios."},
	{ID: 1005, Name: "Nevan", OwnerID: "dante", Value: "Uma guitarra em forma de morcego que libera ondas elétricas e invoca morcegos para atacar à distância."},
	{ID: 1006, Name: "Lucifer", OwnerID: "dante", Value: "Lâminas vermelhas que se transformam em explosivos e se cravam nos inimigos antes de detonar."},
	{ID: 1007, Name: "Shotgun", OwnerID: "dante", Value: "Uma escopeta de curto alcance com poder de fogo devastador em combate próximo."},
	{ID: 1008, Name: "Spiral", OwnerID: "dante", Value: "Um rifle de precisão com disparos perfurantes, ideal para alvos distantes."},
	{ID: 2001, Name: "Beowulf", OwnerID: "rival", Value: "Manoplas e grevas de luz que concentram força devastadora em ataques de curta distância."},
	{ID: 1337, Name: "Yamato", OwnerID: "rival", Value: "Uma katana lendária capaz de cortar o espaço. SERIGY{y4m4t0_cut_1d0r_b3tw33n_w0rlds}"},
}

func main() {
	staticRoot, err := fs.Sub(staticFiles, "static")
	if err != nil {
		log.Fatal(err)
	}

	mux := http.NewServeMux()
	mux.HandleFunc("GET /api/records/{id}", getRecord)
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
