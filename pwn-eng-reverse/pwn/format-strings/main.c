#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void win(void) {
    puts("Acesso concedido! Flag: CTF{exemplo_format_string_medium}");
    exit(0);
}

void setup(void) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
}

void vuln(void) {
    char buffer[128];

    puts("=== Terminal de Diagnóstico ===");
    for (int i = 0; i < 2; i++) {
        printf("\nEntrada [%d/2]: ", i + 1);
        if (!fgets(buffer, sizeof(buffer), stdin)) {
            break;
        }
        buffer[strcspn(buffer, "\n")] = '\0';

        // Vulnerabilidade: entrada do usuário passada diretamente como format string
        printf(buffer);
        puts("");
    }

    puts("Encerrando diagnóstico...");
}

int main(void) {
    setup();
    vuln();
    return 0;
}
