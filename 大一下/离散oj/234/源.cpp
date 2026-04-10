#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>

// 函数声明
void generateFunctions(int* A, int* B, int m, int n, int* currentFunction, int depth);

int main() {
    int m, n;
    int A[10], B[10];

    // 读取集合A和B的元素个数
    scanf("%d %d", &m, &n);

    // 读取集合A
    for (int i = 0; i < m; i++) {
        scanf("%d", &A[i]);
    }

    // 读取集合B
    for (int i = 0; i < n; i++) {
        scanf("%d", &B[i]);
    }

    // 用于存储当前函数的映射关系
    int currentFunction[10];

    // 生成并输出所有函数
    generateFunctions(A, B, m, n, currentFunction, 0);

    return 0;
}

// 递归生成函数
void generateFunctions(int* A, int* B, int m, int n, int* currentFunction, int depth) {
    // 递归基
    if (depth == m) {
        printf("{");
        for (int i = 0; i < m; i++) {
            printf("<%d,%d>", A[i], currentFunction[i]);
            if (i < m - 1) printf(",");
        }
        printf("}\n");
        return;
    }

    // 递归生成所有可能的函数
    for (int j = 0; j < n; j++) {
        currentFunction[depth] = B[j];
        generateFunctions(A, B, m, n, currentFunction, depth + 1);
    }
}
