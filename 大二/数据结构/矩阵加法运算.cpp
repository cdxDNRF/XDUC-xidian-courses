#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100 // 最大非零元素数量

// 定义稀疏矩阵结构
typedef struct {
    int rows;       // 矩阵行数
    int cols;       // 矩阵列数
    int nonZero[MAX]; // 非零元素数组
    int flags[MAX][MAX]; // 标记是否为零
} SparseMatrix;

// 从输入中读取稀疏矩阵
void readMatrix(SparseMatrix *matrix) {
    // 读取二维标记数组
    for (int i = 0; i < matrix->rows; i++) {
        for (int j = 0; j < matrix->cols; j++) {
            scanf("%d", &matrix->flags[i][j]);
        }
    }

    // 读取非零元素数组
    int index = 0;
    for (int i = 0; i < matrix->rows; i++) {
        for (int j = 0; j < matrix->cols; j++) {
            if (matrix->flags[i][j] == 1) {
                scanf("%d", &matrix->nonZero[index++]);
            }
        }
    }
}

// 将稀疏矩阵A和B相加并存储结果到C
void addMatrices(SparseMatrix *A, SparseMatrix *B, SparseMatrix *C) {
    C->rows = A->rows;
    C->cols = A->cols;

    int idxA = 0, idxB = 0, idxC = 0;

    for (int i = 0; i < A->rows; i++) {
        for (int j = 0; j < A->cols; j++) {
            if (A->flags[i][j] == 1 && B->flags[i][j] == 1) {
                // A 和 B 在同一位置都有非零元素
                C->flags[i][j] = 1;
                C->nonZero[idxC++] = A->nonZero[idxA++] + B->nonZero[idxB++];
            } else if (A->flags[i][j] == 1) {
                // 只有 A 有非零元素
                C->flags[i][j] = 1;
                C->nonZero[idxC++] = A->nonZero[idxA++];
            } else if (B->flags[i][j] == 1) {
                // 只有 B 有非零元素
                C->flags[i][j] = 1;
                C->nonZero[idxC++] = B->nonZero[idxB++];
            } else {
                // A 和 B 在同一位置都是零元素
                C->flags[i][j] = 0;
            }
        }
    }
}

// 打印稀疏矩阵
void printMatrix(SparseMatrix *matrix) {
    // 打印标记数组
    for (int i = 0; i < matrix->rows; i++) {
        for (int j = 0; j < matrix->cols; j++) {
            printf("%d ", matrix->flags[i][j]);
        }
        printf("\n");
    }

    // 打印非零元素数组
    for (int i = 0; i < MAX && matrix->nonZero[i] != 0; i++) {
        printf("%d ", matrix->nonZero[i]);
    }
    printf("\n");
}

int main() {
    int n, m;
    printf("请输入矩阵的行数和列数（n m）：");
    scanf("%d %d", &n, &m);

    SparseMatrix A, B, C;
    A.rows = B.rows = C.rows = n;
    A.cols = B.cols = C.cols = m;

    printf("请输入矩阵 A 的 flags 和非零元素：\n");
    readMatrix(&A);

    printf("请输入矩阵 B 的 flags 和非零元素：\n");
    readMatrix(&B);

    // 进行矩阵加法
    addMatrices(&A, &B, &C);

    // 输出结果
    printf("结果矩阵的 flags 和非零元素：\n");
    printMatrix(&C);

    return 0;
}

