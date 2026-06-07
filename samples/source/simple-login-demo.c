#include <stdio.h>
#include <string.h>

int main(void) {
    char user[32];
    printf("Demo user: ");
    if (scanf("%31s", user) != 1) return 1;
    if (strcmp(user, "student") == 0) printf("demo accepted\\n");
    else printf("demo denied\\n");
    return 0;
}
