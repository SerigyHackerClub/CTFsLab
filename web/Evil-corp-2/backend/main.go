package main

import (
	"database/sql"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"strings"

	_ "github.com/mattn/go-sqlite3"
)

var db *sql.DB

type LoginRequest struct {
	Username string `json:"username"`
	Password string `json:"password"`
}

type LoginResponse struct {
	Message string `json:"message,omitempty"`
	Token   string `json:"token,omitempty"`
	Error   string `json:"error,omitempty"`
}

func enableCORS(w *http.ResponseWriter) {
	(*w).Header().Set("Access-Control-Allow-Origin", "*")
	(*w).Header().Set("Access-Control-Allow-Methods", "POST, OPTIONS")
	(*w).Header().Set("Access-Control-Allow-Headers", "Content-Type")
}

func initDB() {
	var err error
	db, err = sql.Open("sqlite3", "./test.db")
	if err != nil {
		log.Fatalln(err)
	}

	createTabela := `
	CREATE TABLE IF NOT EXISTS users (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		username TEXT NOT NULL UNIQUE,
		password TEXT NOT NULL,
		role TEXT DEFAULT 'user'
	);`

	_, err = db.Exec(createTabela)
	if err != nil {
		log.Fatalln("Erro ao criar tabela:", err)
	}

	insertUsers := `
	INSERT INTO users (username, password, role) VALUES
	('admin', 'Serigy{uN10n_b4s3d_2ql_1nj3ct10n_d4t4_3xtr4ct10n}', 'admin'),
	('alice.ferreira', '3x4mpl3_p@ssw0rd_2026', 'user'),
	('bob.silva', 'P@ssw0rd!123', 'user'),
	('carlos.dev', 'c4rl0s_s3cur3_p4ss', 'developer'),
	('diana.suporte', 'sup0rt3_3nt3rpr1s3_2026', 'support'),
	('eduardo.sysadmin', '2ys4dm1n_r00t_4cc3ss', 'admin'),
	('fernanda.qa', 't3st3r_qu4l1ty_4ssur4nc3', 'tester'),
	('gabriel.infra', '1nfr4_23rv3r_m4n4g3r', 'infrastructure'),
	('helen.financeiro', 'f1n4nc3_23cr3t_p4ss', 'user'),
	('igor.mkt', 'm4rk3t1ng_c4mp41gn_2026', 'user'),
	('juliana.rh', 'rh_h2_m4n4g3m3nt_k3y', 'user'),
	('lucas.sec', '23cur1ty_4ud1t0r_4cc3ss', 'auditor'),
	('mateus.intern', 'st4g14r10_t3c_2026', 'intern'),
	('natalia.analyst', 'd4t4_4n4lyst_qu3ry_p4ss', 'analyst'),
	('bot_backup', 'b4ckup_4ut0m4t10n_23rv1c3_k3y', 'service_account'),
	('bot_ci_cd', 'd3pl0y_p1p3l1n3_t0k3n_2026', 'service_account')
	ON CONFLICT(username) DO UPDATE SET
		password = excluded.password,
		role = excluded.role;`

	_, err = db.Exec(insertUsers)
	if err != nil {
		log.Fatalln("Erro ao inserir dados:", err)
	}
}

func loginHandler(w http.ResponseWriter, r *http.Request) {
	enableCORS(&w)
	w.Header().Set("Content-Type", "application/json")

	if r.Method == http.MethodOptions {
		w.WriteHeader(http.StatusOK)
		return
	}

	if r.Method != http.MethodPost {
		w.WriteHeader(http.StatusMethodNotAllowed)
		json.NewEncoder(w).Encode(LoginResponse{Error: "Método não permitido"})
		return
	}

	var req LoginRequest
	contentType := r.Header.Get("Content-Type")

	if strings.HasPrefix(contentType, "application/json") {
		if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
			w.WriteHeader(http.StatusBadRequest)
			json.NewEncoder(w).Encode(LoginResponse{Error: "Requisição inválida"})
			return
		}
	} else {
		username := r.FormValue("username")
		password := r.FormValue("password")
		req.Username = username
		req.Password = password
	}

	query := fmt.Sprintf("SELECT id, username, role FROM users WHERE username = '%s' AND password = '%s'", req.Username, req.Password)
	fmt.Printf("[LOG] QUERY executada: %s\n", query)

	var id int
	var user, role string

	err := db.QueryRow(query).Scan(&id, &user, &role)
	if err != nil {
		if err == sql.ErrNoRows {
			w.WriteHeader(http.StatusUnauthorized)
			json.NewEncoder(w).Encode(LoginResponse{Error: "Usuário ou senha inválidos"})
			return
		}
		w.WriteHeader(http.StatusInternalServerError)
		json.NewEncoder(w).Encode(LoginResponse{Error: fmt.Sprintf("Erro no SQL: %v", err)})
		return
	}

	w.WriteHeader(http.StatusOK)
	json.NewEncoder(w).Encode(LoginResponse{
		Message: fmt.Sprintf("Bem-vindo, %s! Autenticação realizada com sucesso.", user),
		Token:   "session_token_example",
	})
}

func main() {
	initDB()
	defer db.Close()

	http.HandleFunc("/health", func(w http.ResponseWriter, r *http.Request) {
		w.WriteHeader(http.StatusOK)
		w.Write([]byte("ok"))
	})
	http.HandleFunc("/login", loginHandler)

	fmt.Println("Servidor rodando em http://localhost:5500")
	log.Fatal(http.ListenAndServe(":5500", nil))
}
