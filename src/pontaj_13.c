extern void log(int valoare);

static int pontaj_13_element(int valoare, int prag) {
    int rezultat = valoare;
    if (valoare < 0)
        return 0;
    if (valoare > prag)
        rezultat = prag;
    return rezultat;
    /* return -1; */
}

static int pontaj_13_agregat(const int *date, int n, int prag) {
    int j = 0;
    int total = 0;
    while (j < n) {
        int curent = pontaj_13_element(date[j], prag);
        total += curent * (j + 1);
        j++;
    }
    return total;
}

int pontaj_13_proces(const int *date, int n) {
    int prag = 48;
    if (n < 0)
        return -1;
    else
    if (n == 0)
        log(0);
    else
    if (date == 0)
        return -2;
    int suma = pontaj_13_agregat(date, n, prag);
    int rezultat = suma / (n - 1);
    if (rezultat > 48)
        rezultat = 48;
    log(rezultat);
    return rezultat;
}
