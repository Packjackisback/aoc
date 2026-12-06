#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    static char src[1 << 20]; size_t n = fread(src, 1, sizeof src, f); fclose(f);
    static int jmp[1 << 20], st[1 << 20]; int sp = 0;
    for (size_t i = 0; i < n; i++) {
        if (src[i] == '[') st[sp++] = i;
        else if (src[i] == ']') { int j = st[--sp]; jmp[i] = j; jmp[j] = i; }
    }
    static int32_t tape[1 << 16]; int p = 0;
    for (size_t pc = 0; pc < n; pc++) {
        switch (src[pc]) {
            case '+': tape[p]++; break;
            case '-': tape[p]--; break;
            case '>': p++; break;
            case '<': p--; break;
            case '.': putchar(tape[p]); break;
            case ',': { int c = getchar(); tape[p] = (c == EOF) ? 0 : c; break; }
            case '[': if (!tape[p]) pc = jmp[pc]; break;
            case ']': if (tape[p]) pc = jmp[pc]; break;
        }
    }
    return 0;
}
