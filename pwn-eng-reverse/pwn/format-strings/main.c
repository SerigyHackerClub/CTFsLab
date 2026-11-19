#include <stdio.h>
#include <stdlib.h>


int main(int argc, char * argv[]) {

  if( argc < 2) {
    fprintf(stderr, "Programa precisa de 2 argumentos para executar");
    exit(EXIT_FAILURE);
  }

  for(int i = 0; i < argc; i++) {
    printf("argumento[%d] = %s\n", i, argv[i]);
  }

  char *user_input;
  user_input = argv[1];
  FILE *output_file = fopen("output.txt", "w");
  fprintf(output_file, user_input);
  fclose(output_file);

  return 0;
}
