#include <stdio.h>
#include <stdlib.h>
extern int pontaj_13_proces(const int *, int);
static int apeluri, ultima;
void log(int v) { ++apeluri; ultima = v; printf("log(%d)\n", v); fflush(stdout); }
int main(int argc, char **argv) {
    if (argc < 3) return 2;
    int n = atoi(argv[1]);
    int *date = NULL;
    if (argv[2][0] != 'N') {
        int size = n > 0 ? n : 1;
        date = malloc((size_t)size * sizeof(*date));
        if (!date) return 2;
        for (int i=0; i<size; ++i) date[i] = atoi(argv[2][0] == 'F' ? argv[3] : argv[2+i]);
    }
    int r = pontaj_13_proces(date, n);
    printf("retur=%d apeluri=%d ultima=%d\n", r, apeluri, ultima);
    free(date);
    return 0;
}
