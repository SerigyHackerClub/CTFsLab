package main

import (
	"crypto/rand"
	"embed"
	"encoding/hex"
	"encoding/json"
	"log"
	"net/http"
	"os"
	"sync"
)

//go:embed static
var staticFiles embed.FS

// A flag fica apenas no binário do servidor e é entregue somente após
// autenticação válida — nunca é servida como arquivo estático.
const flag = "SERIGY{cr3d3nc1al_padrao_da_muralha}"

const sessionCookie = "nights_watch_session"

// Credenciais padrão deixadas pelos antigos administradores da Patrulha.
// A vulnerabilidade intencional deste laboratório é exatamente essa.
const (
	defaultUser = "admin"
	passwordA   = "admin"
	passwordB   = "password"
)

var (
	mu       sync.Mutex
	sessions = make(map[string]string) // token -> usuário autenticado
)

func main() {
	mux := http.NewServeMux()

	mux.HandleFunc("GET /", func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path != "/" {
			http.NotFound(w, r)
			return
		}
		servePage(w, "index.html")
	})
	// Painel de login "escondido": sem links a partir da homepage pública.
	// Quem fizer recon (robots.txt) encontra a pista.
	mux.HandleFunc("GET /admin", func(w http.ResponseWriter, r *http.Request) {
		if isAuthenticated(r) {
			http.Redirect(w, r, "/dashboard", http.StatusSeeOther)
			return
		}
		servePage(w, "admin.html")
	})
	mux.HandleFunc("GET /dashboard", dashboardHandler)
	mux.HandleFunc("GET /robots.txt", func(w http.ResponseWriter, r *http.Request) {
		serveAsset(w, "robots.txt", "text/plain; charset=utf-8")
	})
	mux.HandleFunc("GET /styles.css", func(w http.ResponseWriter, r *http.Request) {
		serveAsset(w, "styles.css", "text/css; charset=utf-8")
	})
	mux.HandleFunc("GET /login.js", func(w http.ResponseWriter, r *http.Request) {
		serveAsset(w, "login.js", "text/javascript; charset=utf-8")
	})
	mux.HandleFunc("GET /dashboard.js", func(w http.ResponseWriter, r *http.Request) {
		serveAsset(w, "dashboard.js", "text/javascript; charset=utf-8")
	})
	mux.HandleFunc("POST /api/login", loginHandler)
	mux.HandleFunc("GET /api/flag", flagHandler)
	mux.HandleFunc("POST /api/logout", logoutHandler)

	addr := os.Getenv("APP_ADDR")
	if addr == "" {
		addr = "127.0.0.1:8080"
	}

	log.Printf("Credencial da Muralha disponível em %s", addr)
	log.Fatal(http.ListenAndServe(addr, mux))
}

func loginHandler(w http.ResponseWriter, r *http.Request) {
	var req struct {
		Username string `json:"username"`
		Password string `json:"password"`
	}
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		writeJSON(w, http.StatusBadRequest, map[string]string{"error": "requisição inválida"})
		return
	}

	if req.Username != defaultUser || (req.Password != passwordA && req.Password != passwordB) {
		writeJSON(w, http.StatusUnauthorized, map[string]string{"error": "Credenciais inválidas. O Corvo Branco não reconhece esse nome."})
		return
	}

	token, err := newToken()
	if err != nil {
		writeJSON(w, http.StatusInternalServerError, map[string]string{"error": "falha ao abrir sessão"})
		return
	}

	mu.Lock()
	sessions[token] = req.Username
	mu.Unlock()

	http.SetCookie(w, &http.Cookie{
		Name:     sessionCookie,
		Value:    token,
		Path:     "/",
		HttpOnly: true,
		SameSite: http.SameSiteLaxMode,
		MaxAge:   3600,
	})

	writeJSON(w, http.StatusOK, map[string]any{"ok": true, "redirect": "/dashboard"})
}

func dashboardHandler(w http.ResponseWriter, r *http.Request) {
	if !isAuthenticated(r) {
		http.Redirect(w, r, "/", http.StatusSeeOther)
		return
	}
	servePage(w, "dashboard.html")
}

func flagHandler(w http.ResponseWriter, r *http.Request) {
	if !isAuthenticated(r) {
		writeJSON(w, http.StatusUnauthorized, map[string]string{"error": "sessão ausente ou expirada"})
		return
	}
	writeJSON(w, http.StatusOK, map[string]string{"flag": flag})
}

func logoutHandler(w http.ResponseWriter, r *http.Request) {
	if c, err := r.Cookie(sessionCookie); err == nil {
		mu.Lock()
		delete(sessions, c.Value)
		mu.Unlock()
	}
	http.SetCookie(w, &http.Cookie{
		Name:     sessionCookie,
		Value:    "",
		Path:     "/",
		HttpOnly: true,
		MaxAge:   -1,
	})
	writeJSON(w, http.StatusOK, map[string]bool{"ok": true})
}

func isAuthenticated(r *http.Request) bool {
	c, err := r.Cookie(sessionCookie)
	if err != nil {
		return false
	}
	mu.Lock()
	_, ok := sessions[c.Value]
	mu.Unlock()
	return ok
}

func newToken() (string, error) {
	b := make([]byte, 32)
	if _, err := rand.Read(b); err != nil {
		return "", err
	}
	return hex.EncodeToString(b), nil
}

func servePage(w http.ResponseWriter, name string) {
	serveAsset(w, name, "text/html; charset=utf-8")
}

func serveAsset(w http.ResponseWriter, name, contentType string) {
	data, err := staticFiles.ReadFile("static/" + name)
	if err != nil {
		http.NotFound(w, nil)
		return
	}
	w.Header().Set("Content-Type", contentType)
	w.Header().Set("Cache-Control", "no-store")
	_, _ = w.Write(data)
}

func writeJSON(w http.ResponseWriter, status int, value any) {
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	w.WriteHeader(status)
	if err := json.NewEncoder(w).Encode(value); err != nil {
		log.Printf("falha ao escrever resposta JSON: %v", err)
	}
}
