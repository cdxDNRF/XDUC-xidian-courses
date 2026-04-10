#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_ELEMENTS 10
#define MAX_ELEMENT_SIZE 100

void parseSet(char* input, char set[][MAX_ELEMENT_SIZE], int* size) {
    *size = 0;
    char* token = strtok(input, "{},");
    while (token != NULL) {
        strcpy(set[(*size)++], token);
        token = strtok(NULL, "{},");
    }
}

void generateSubsets(char set[][MAX_ELEMENT_SIZE], int size, char subsets[][MAX_ELEMENTS * MAX_ELEMENT_SIZE], int* subsetCount) {
    *subsetCount = 0;
    int totalSubsets = 1 << size;
    for (int i = 0; i < totalSubsets; i++) {
        int index = 0;
        char subset[MAX_ELEMENTS * MAX_ELEMENT_SIZE] = "";
        strcat(subset, "{");
        for (int j = 0; j < size; j++) {
            if (i & (1 << j)) {
                if (index > 0) {
                    strcat(subset, ",");
                }
                strcat(subset, set[j]);
                index++;
            }
        }
        strcat(subset, "}");
        strcpy(subsets[(*subsetCount)++], subset);
    }
}

int compare(const void* a, const void* b) {
    char* strA = (char*)a;
    char* strB = (char*)b;
    int lenA = strlen(strA);
    int lenB = strlen(strB);

    if (lenA != lenB) {
        return lenA - lenB;
    }
    return strcmp(strA, strB);
}

void printSubsets(char subsets[][MAX_ELEMENTS * MAX_ELEMENT_SIZE], int subsetCount) {
    qsort(subsets, subsetCount, MAX_ELEMENTS * MAX_ELEMENT_SIZE, compare);
    for (int i = 0; i < subsetCount; i++) {
        printf("%s\n", subsets[i]);
    }
}

int main() {
    char input[1000];
    char set[MAX_ELEMENTS][MAX_ELEMENT_SIZE];
    char subsets[1 << MAX_ELEMENTS][MAX_ELEMENTS * MAX_ELEMENT_SIZE];
    int size, subsetCount;

    // 读取输入
    fgets(input, sizeof(input), stdin);
    input[strcspn(input, "\n")] = '\0';

    // 解析集合
    parseSet(input, set, &size);

    // 生成子集
    generateSubsets(set, size, subsets, &subsetCount);

    // 输出子集
    printSubsets(subsets, subsetCount);

    return 0;
}
