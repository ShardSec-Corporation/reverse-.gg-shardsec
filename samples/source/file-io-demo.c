#include <stdio.h>

int main(void) {
    FILE *f = fopen("lab-output.txt", "w");
    if (!f) return 1;
    fputs("safe lab output\\n", f);
    fclose(f);
    puts("wrote lab-output.txt");
    return 0;
}
