#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>

#define n 100
// 函数声明
int check_reflexive(int n, int matrix[n][n]);
int check_symmetric(int n, int matrix[n][n]);
int check_transitive(int n, int matrix[n][n]);

int main() {
    int n;
    scanf("%d", &n); // 读取矩阵维度

    int matrix[n][n]; // 定义关系矩阵
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            scanf("%d", &matrix[i][j]); // 读取矩阵元素
        }
    }

    // 检查自反性、对称性和传递性
    if (check_reflexive(n) && check_symmetric(n) && check_transitive(n)) {
        printf("yes\n"); // 如果是等价关系
    }
    else {
        printf("no\n"); // 如果不是等价关系
    }

    return 0;
}

// 检查自反性
int check_reflexive(int n, int matrix[n][n]) {
    for (int i = 0; i < n; ++i) {
        if (matrix[i][i] != 1) { // 主对角线上的元素必须是1
            return 0;
        }
    }
    return 1;
}

// 检查对称性
int check_symmetric(int n, int matrix[n][n]) {
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < i; ++j) {
            if (matrix[i][j] != matrix[j][i]) { // 矩阵应该关于主对角线对称
                return 0;
            }
        }
    }
    return 1;
}

// 检查传递性
int check_transitive(int n, int matrix[n][n]) {
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (matrix[i][j] == 1) { // 如果i到j有关系
                for (int k = 0; k < n; ++k) {
                    if (matrix[j][k] == 1 && matrix[i][k] != 1) { // 检查是否存在传递性
                        return 0;
                    }
                }
            }
        }
    }
    return 1;
}