#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>

// 函数声明
void generateFunctions(int* A, int* B, int m, int n, int* currentFunction, int depth, int* usedB, int* usedBCount);
int isSurjective(int* usedBCount, int n);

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
    int usedB[10] = { 0 }; // 用于记录B中每个元素是否被映射
    int usedBCount[10] = { 0 }; // 用于记录B中每个元素被映射的次数

    // 生成并输出所有满射函数
    generateFunctions(A, B, m, n, currentFunction, 0, usedB, usedBCount);

    return 0;
}

// 检查是否是满射
int isSurjective(int* usedBCount, int n) {
    for (int i = 0; i < n; i++) {
        if (usedBCount[i] == 0) {
            return 0;
        }
    }
    return 1;
}

// 递归生成函数
void generateFunctions(int* A, int* B, int m, int n, int* currentFunction, int depth, int* usedB, int* usedBCount) {
    if (depth == m) {
        if (isSurjective(usedBCount, n)) {
            printf("{");
            for (int i = 0; i < m; i++) {
                printf("<%d,%d>", A[i], currentFunction[i]);
                if (i < m - 1) printf(",");
            }
            printf("}\n");
        }
        return;
    }

    for (int j = 0; j < n; j++) {
        currentFunction[depth] = B[j];
        usedBCount[j]++;
        generateFunctions(A, B, m, n, currentFunction, depth + 1, usedB, usedBCount);
        usedBCount[j]--;
    }
}
