#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX_ELEMENTS 1000
#define MAX_ELEMENT_SIZE 100

void parseSet(char* input, char set[][MAX_ELEMENT_SIZE], int* size) {
    *size = 0;
    char* token = strtok(input, "{},");
    while (token != NULL) {
        strcpy(set[(*size)++], token);
        token = strtok(NULL, "{},");
    }
}

int compare(const void* a, const void* b) {
    return strcmp((char*)a, (char*)b);
}

int areSetsEqual(char setA[][MAX_ELEMENT_SIZE], int sizeA, char setB[][MAX_ELEMENT_SIZE], int sizeB) {
    if (sizeA != sizeB) {
        return 0;
    }
    for (int i = 0; i < sizeA; i++) {
        if (strcmp(setA[i], setB[i]) != 0) {
            return 0;
        }
    }
    return 1;
}

int main() {
    char inputA[MAX_ELEMENTS * MAX_ELEMENT_SIZE];
    char inputB[MAX_ELEMENTS * MAX_ELEMENT_SIZE];
    char setA[MAX_ELEMENTS][MAX_ELEMENT_SIZE];
    char setB[MAX_ELEMENTS][MAX_ELEMENT_SIZE];
    int sizeA, sizeB;

    // 读取输入
    fgets(inputA, sizeof(inputA), stdin);
    fgets(inputB, sizeof(inputB), stdin);

    // 移除换行符
    inputA[strcspn(inputA, "\n")] = '\0';
    inputB[strcspn(inputB, "\n")] = '\0';

    // 解析集合
    parseSet(inputA, setA, &sizeA);
    parseSet(inputB, setB, &sizeB);

    // 排序集合
    qsort(setA, sizeA, MAX_ELEMENT_SIZE, compare);
    qsort(setB, sizeB, MAX_ELEMENT_SIZE, compare);

    // 比较集合
    if (areSetsEqual(setA, sizeA, setB, sizeB)) {
        printf("Yes\n");
    }
    else {
        printf("No\n");
    }

    return 0;
}
