#include <stdio.h>
#include <string.h>

int main(int argc, char **argv) {
    const char *expected = "LAB-DEMO-STRING";
    if (argc < 2) { puts("usage: string-check-demo value"); return 1; }
    if (strcmp(argv[1], expected) == 0) puts("lab string matched");
    else puts("lab string not matched");
    return 0;
}
