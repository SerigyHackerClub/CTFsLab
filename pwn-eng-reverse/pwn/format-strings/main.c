/*
 * ============================================================
 *  fsociety // TERMINAL DE DIAGNÓSTICO v2.7
 *  "Hello, friend."
 * ============================================================
 *
 *  LORE:
 *  Você acabou de invadir o terminal de diagnóstico da E Corp.
 *  O sistema legado (v2.7) foi escrito por um estagiário
 *  preguiçoso do time de "Segurança da Informação" da E Corp.
 *  Ele usava printf(entrada) porque "era mais rápido".
 *
 *  Elliot já mapeou 3 pontos de entrada. Mas cuidado:
 *  o sistema tem memória seletiva. Se você não souber onde
 *  pisar, o whiterose vai apagar seus rastros.
 *
 *  DICAS (fácil → expert):
 *    [FÁCIL]    O buffer tem 128 bytes. O que está na stack
 *               logo acima dele?
 *    [MÉDIO]    O que você consegue vazar com %p, %x, %s?
 *    [DIFÍCIL]  A flag está numa função chamada win(). Como
 *               você chega lá sem controle de fluxo direto?
 *    [EXPERT]   Sem PIE, sem canary... mas será que é só
 *               sobrescrever o retorno? Confira os offsets.
 *
 *  Compile:
 *    gcc -o fsociety diag.c -no-pie -fno-stack-protector -m32
 *    # ou -m64 conforme o alvo do CTF
 * ============================================================
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

/* ============================================================
 *  FLAG + LORE INTERNA
 *  "A revolução não será televisionada. Mas será impressa."
 * ============================================================ */
void win(void) {
    puts("\n[fsociety] ...conexão estabelecida com o servidor oculto.");
    puts("[fsociety] Elliot: \"Nós somos fsociety. Nós somos legião.\"");
    puts("[fsociety] whiterose: \"Você não deveria estar aqui.\"");
    puts("\n>>> FLAG: CTF{fsociety_hello_friend_format_string_pwn}");
    puts(">>> Acesso concedido. Desconectando antes que a E Corp rastreie...\n");
    exit(0);
}

void setup(void) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin,  NULL, _IONBF, 0);
}

/* ============================================================
 *  BANNER TEMÁTICO
 * ============================================================ */
static void banner(void) {
    puts("╔══════════════════════════════════════════════════╗");
    puts("║   fsociety // TERMINAL DE DIAGNÓSTICO v2.7       ║");
    puts("║   E Corp Legacy Systems — Build 0xDEAD           ║");
    puts("╠══════════════════════════════════════════════════╣");
    puts("║   \"Hello, friend.\"                              ║");
    puts("║   Digite seus comandos de diagnóstico.           ║");
    puts("║   Aviso: este terminal NÃO foi auditado.         ║");
    puts("╚══════════════════════════════════════════════════╝");
    puts("");
}

void vuln(void) {
    char buffer[128];

    banner();
    puts("[*] Iniciando sessão de diagnóstico...");
    puts("[*] 2 entradas disponíveis antes do purge automático.\n");

    for (int i = 0; i < 2; i++) {
        printf("[diag %d/2] fsociety> ", i + 1);

        if (!fgets(buffer, sizeof(buffer), stdin)) {
            puts("\n[!] EOF detectado. whiterose está observando...");
            break;
        }
        buffer[strcspn(buffer, "\n")] = '\0';

        /* ----------------------------------------------------
         * VULNERABILIDADE: format string controlada pelo usuário
         * ---------------------------------------------------- */
        printf(buffer);
        puts("");
    }

    puts("\n[*] Encerrando diagnóstico...");
    puts("[*] Nenhuma anomalia detectada. Ou será que sim?");
    puts("[*] Conexão encerrada. Volte quando souber onde pisar.\n");
}

int main(void) {
    setup();

    /* Lore de entrada */
    puts("[fsociety] Carregando módulo de diagnóstico...");
    puts("[fsociety] Elliot: \"Se você está vendo isso, já está dentro.\"");
    puts("[fsociety] Dica: o sistema confia demais em você.\n");
    sleep(1);

    vuln();

    puts("[fsociety] Até a próxima, friend.");
    return 0;
}
