#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>

#define MAX_ELEMENTS 100

void complement(double A[], int n, double result[]) {
    for (int i = 0; i < n; i++) {
        result[i] = 1.0 - A[i];
    }
}

void intersection(double A[], double B[], int n, double result[]) {
    for (int i = 0; i < n; i++) {
        result[i] = A[i] < B[i] ? A[i] : B[i];
    }
}

void unionSet(double A[], double B[], int n, double result[]) {
    for (int i = 0; i < n; i++) {
        result[i] = A[i] > B[i] ? A[i] : B[i];
    }
}

void printSet(double set[], int n) {
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            printf(" ");
        }
        printf("%.6f", set[i]);
    }
    printf("\n");
}

int main() {
    int n, T;
    double A[MAX_ELEMENTS], B[MAX_ELEMENTS], result[MAX_ELEMENTS];

    // 输入集合大小
    scanf("%d", &n);

    // 输入模糊集合A
    for (int i = 0; i < n; i++) {
        scanf("%lf", &A[i]);
    }

    // 输入模糊集合B
    for (int i = 0; i < n; i++) {
        scanf("%lf", &B[i]);
    }

    // 输入操作类型
    scanf("%d", &T);

    // 根据操作类型进行相应的运算
    if (T == 1) {
        intersection(A, B, n, result);
    }
    else if (T == 2) {
        unionSet(A, B, n, result);
    }
    else if (T == 3) {
        complement(A, n, result);
    }

    // 输出结果
    printSet(result, n);

    return 0;
}
