#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX_ELEMENTS 4
#define MAX_RELATIONS 16

void parseSet(char* input, char set[][MAX_ELEMENTS], int* size) {
    *size = 0;
    char* token = strtok(input, "{,}");
    while (token != NULL) {
        strcpy(set[(*size)++], token);
        token = strtok(NULL, "{,}");
    }
}

void generateRelations(char set[][MAX_ELEMENTS], int size, char relations[][MAX_ELEMENTS * 2], int* relationCount) {
    *relationCount = 0;
    for (int i = 0; i < size; i++) {
        for (int j = 0; j < size; j++) {
            sprintf(relations[(*relationCount)++], "<%s,%s>", set[i], set[j]);
        }
    }
}

void printRelations(char relations[][MAX_ELEMENTS * 2], int* indices, int count) {
    printf("{");
    for (int i = 0; i < count; i++) {
        if (i > 0) printf(",");
        printf("%s", relations[indices[i]]);
    }
    printf("}\n");
}

int isReflexive(int* relationMatrix, int size) {
    for (int i = 0; i < size; i++) {
        if (!(relationMatrix[i * size + i])) {
            return 0;
        }
    }
    return 1;
}

int isSymmetric(int* relationMatrix, int size) {
    for (int i = 0; i < size; i++) {
        for (int j = 0; j < size; j++) {
            if (relationMatrix[i * size + j] && !relationMatrix[j * size + i]) {
                return 0;
            }
        }
    }
    return 1;
}

void findRelations(char set[][MAX_ELEMENTS], int size, char relations[][MAX_ELEMENTS * 2], int relationCount) {
    int totalSubsets = 1 << relationCount;
    int relationMatrix[MAX_RELATIONS];
    int indices[MAX_RELATIONS];
    printf("zifan:\n");
    for (int i = 0; i < totalSubsets; i++) {
        int count = 0;
        memset(relationMatrix, 0, sizeof(relationMatrix));
        for (int j = 0; j < relationCount; j++) {
            if (i & (1 << j)) {
                indices[count++] = j;
                int row = j / size;
                int col = j % size;
                relationMatrix[row * size + col] = 1;
            }
        }
        if (isReflexive(relationMatrix, size)) {
            printRelations(relations, indices, count);
        }
    }
    printf("duichen:\n");
    for (int i = 0; i < totalSubsets; i++) {
        int count = 0;
        memset(relationMatrix, 0, sizeof(relationMatrix));
        for (int j = 0; j < relationCount; j++) {
            if (i & (1 << j)) {
                indices[count++] = j;
                int row = j / size;
                int col = j % size;
                relationMatrix[row * size + col] = 1;
            }
        }
        if (isSymmetric(relationMatrix, size)) {
            printRelations(relations, indices, count);
        }
    }
}

int main() {
    int n;
    char input[100];
    char set[MAX_ELEMENTS][MAX_ELEMENTS];
    char relations[MAX_RELATIONS][MAX_ELEMENTS * 2];
    int size, relationCount;

    scanf("%d", &n);
    getchar(); // Consume newline
    fgets(input, sizeof(input), stdin);
    input[strcspn(input, "\n")] = '\0';

    parseSet(input, set, &size);
    generateRelations(set, size, relations, &relationCount);
    findRelations(set, size, relations, relationCount);

    return 0;
}
