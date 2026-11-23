#include <stdlib.h>
int main() {
    // Vulnerabilidade intencional: chama "whoami" sem caminho completo (PATH hijack) e roda como root (SUID).
    system("whoami > /tmp/check_status.log");
    return 0;
}
