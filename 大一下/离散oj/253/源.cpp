#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX_ELEMENTS 100

void parseSet(char* input, char set[][MAX_ELEMENTS], int* size) {
    *size = 0;
    if (strcmp(input, "{}") == 0) {
        return;
    }

    char* token = strtok(input, "{,}");
    while (token != NULL) {
        strcpy(set[(*size)++], token);
        token = strtok(NULL, "{,}");
    }
}

void printSet(char set[][MAX_ELEMENTS], int size) {
    printf("{");
    for (int i = 0; i < size; i++) {
        if (i > 0) printf(",");
        printf("%s", set[i]);
    }
    printf("}\n");
}

int compareStrings(const void* a, const void* b) {
    return strcmp((char*)a, (char*)b);
}

void setUnion(char setA[][MAX_ELEMENTS], int sizeA, char setB[][MAX_ELEMENTS], int sizeB) {
    char result[MAX_ELEMENTS][MAX_ELEMENTS];
    int sizeResult = 0;
    for (int i = 0; i < sizeA; i++) {
        strcpy(result[sizeResult++], setA[i]);
    }
    for (int i = 0; i < sizeB; i++) {
        int found = 0;
        for (int j = 0; j < sizeA; j++) {
            if (strcmp(setB[i], setA[j]) == 0) {
                found = 1;
                break;
            }
        }
        if (!found) {
            strcpy(result[sizeResult++], setB[i]);
        }
    }
    qsort(result, sizeResult, MAX_ELEMENTS, compareStrings);
    printSet(result, sizeResult);
}

void setIntersection(char setA[][MAX_ELEMENTS], int sizeA, char setB[][MAX_ELEMENTS], int sizeB) {
    char result[MAX_ELEMENTS][MAX_ELEMENTS];
    int sizeResult = 0;
    for (int i = 0; i < sizeA; i++) {
        for (int j = 0; j < sizeB; j++) {
            if (strcmp(setA[i], setB[j]) == 0) {
                strcpy(result[sizeResult++], setA[i]);
                break;
            }
        }
    }
    qsort(result, sizeResult, MAX_ELEMENTS, compareStrings);
    printSet(result, sizeResult);
}

void setDifference(char setA[][MAX_ELEMENTS], int sizeA, char setB[][MAX_ELEMENTS], int sizeB) {
    char result[MAX_ELEMENTS][MAX_ELEMENTS];
    int sizeResult = 0;
    for (int i = 0; i < sizeA; i++) {
        int found = 0;
        for (int j = 0; j < sizeB; j++) {
            if (strcmp(setA[i], setB[j]) == 0) {
                found = 1;
                break;
            }
        }
        if (!found) {
            strcpy(result[sizeResult++], setA[i]);
        }
    }
    qsort(result, sizeResult, MAX_ELEMENTS, compareStrings);
    printSet(result, sizeResult);
}

void setSymmetricDifference(char setA[][MAX_ELEMENTS], int sizeA, char setB[][MAX_ELEMENTS], int sizeB) {
    char result[MAX_ELEMENTS][MAX_ELEMENTS];
    int sizeResult = 0;
    for (int i = 0; i < sizeA; i++) {
        int found = 0;
        for (int j = 0; j < sizeB; j++) {
            if (strcmp(setA[i], setB[j]) == 0) {
                found = 1;
                break;
            }
        }
        if (!found) {
            strcpy(result[sizeResult++], setA[i]);
        }
    }
    for (int i = 0; i < sizeB; i++) {
        int found = 0;
        for (int j = 0; j < sizeA; j++) {
            if (strcmp(setB[i], setA[j]) == 0) {
                found = 1;
                break;
            }
        }
        if (!found) {
            strcpy(result[sizeResult++], setB[i]);
        }
    }
    qsort(result, sizeResult, MAX_ELEMENTS, compareStrings);
    printSet(result, sizeResult);
}

int main() {
    char inputA[MAX_ELEMENTS * 2];
    char inputB[MAX_ELEMENTS * 2];
    char setA[MAX_ELEMENTS][MAX_ELEMENTS];
    char setB[MAX_ELEMENTS][MAX_ELEMENTS];
    int sizeA, sizeB;

    fgets(inputA, sizeof(inputA), stdin);
    fgets(inputB, sizeof(inputB), stdin);
    inputA[strcspn(inputA, "\n")] = '\0';
    inputB[strcspn(inputB, "\n")] = '\0';

    parseSet(inputA, setA, &sizeA);
    parseSet(inputB, setB, &sizeB);

    setUnion(setA, sizeA, setB, sizeB);
    setIntersection(setA, sizeA, setB, sizeB);
    setDifference(setA, sizeA, setB, sizeB);
    setSymmetricDifference(setA, sizeA, setB, sizeB);

    return 0;
}
