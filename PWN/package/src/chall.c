#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void win() {
    char flag[128];
    FILE *f = fopen("flag.txt", "r");
    if (!f) {
        puts("flag.txt not found on server!");
        exit(1);
    }
    fgets(flag, sizeof(flag), f);
    printf("Chuc mung ban da lay duoc flag: %s\n", flag);
    fclose(f);
}

void vuln() {
    char name[64];
    puts("=== BABY OVERFLOW ===");
    printf("Nhap ten cua ban: ");
    fflush(stdout);
    gets(name);   // lo hong: khong kiem tra do dai -> buffer overflow
    printf("Xin chao, %s!\n", name);
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    vuln();
    return 0;
}
