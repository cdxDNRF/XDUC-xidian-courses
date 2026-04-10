#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>

void swap(int* a, int* b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

void printFunction(int* A, int* B, int m) {
    printf("{");
    for (int i = 0; i < m; i++) {
        printf("<%d,%d>", A[i], B[i]);
        if (i < m - 1) printf(",");
    }
    printf("}\n");
}

void generatePermutations(int* A, int* B, int m, int n, int depth) {
    if (depth == m) {
        printFunction(A, B, m);
        return;
    }
    for (int i = depth; i < n; i++) {
        swap(&B[depth], &B[i]);
        generatePermutations(A, B, m, n, depth + 1);
        swap(&B[depth], &B[i]);
    }
}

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

    // 生成并输出所有单射函数
    generatePermutations(A, B, m, n, 0);

    return 0;
}
