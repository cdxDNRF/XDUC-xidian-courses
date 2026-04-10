#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX_ELEMENTS 100

void parseSet(char* input, char set[][MAX_ELEMENTS], int* size) {
    *size = 0;
    char* token = strtok(input, "{,}");
    while (token != NULL) {
        strcpy(set[(*size)++], token);
        token = strtok(NULL, "{,}");
    }
}

void printRelations(char set[][MAX_ELEMENTS], int size) {
    char relations[MAX_ELEMENTS * MAX_ELEMENTS][MAX_ELEMENTS * 2];
    int count = 0;

    // Generate all possible relations
    for (int i = 0; i < size; i++) {
        for (int j = 0; j < size; j++) {
            sprintf(relations[count++], "<%s,%s>", set[i], set[j]);
        }
    }
// Print all subsets of the relations set
    int total = 1 << count; // 2^count
    for (int i = 0; i < total; i++) {
        printf("{");
        int first = 1;
        for (int j = 0; j < count; j++) {
            if (i & (1 << j)) {
                if (!first) printf(",");
                printf("%s", relations[j]);
                first = 0;
            }
        }
        printf("}\n");
    }
}

int main() {
    int n;
    char input[MAX_ELEMENTS * 2];
    char set[MAX_ELEMENTS][MAX_ELEMENTS];
    int size;

    scanf("%d", &n);
    getchar(); // To consume newline character
    fgets(input, sizeof(input), stdin);
    input[strcspn(input, "\n")] = '\0';

    parseSet(input, set, &size);
    printRelations(set, size);

    return 0;
}
