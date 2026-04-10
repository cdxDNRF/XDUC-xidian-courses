#include <stdio.h>

int main() {
    int n, m;
    scanf("%d %d", &n, &m);

    int matrix[n][m];

    // 输入矩阵
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &matrix[i][j]);
        }
    }

    int found = 0; // 标记是否找到马鞍点

    // 遍历矩阵寻找马鞍点
    for (int i = 0; i < n; i++) {
        int minCol = 0; // 假设第i行的第一个元素是最小值
        for (int j = 1; j < m; j++) {
            if (matrix[i][j] < matrix[i][minCol]) {
                minCol = j; // 更新最小值的列索引
            }
        }

        // 检查该元素是否是所在列的最大值
        int isSaddlePoint = 1;
        for (int k = 0; k < n; k++) {
            if (matrix[k][minCol] > matrix[i][minCol]) {
                isSaddlePoint = 0;
                break;
            }
        }

        // 如果是马鞍点，输出其位置和值
        if (isSaddlePoint) {
            printf("%d %d %d\n", i + 1, minCol + 1, matrix[i][minCol]);
            found = 1;
        }
    }

    // 如果没有找到马鞍点，输出NO
    if (!found) {
        printf("NO\n");
    }

    return 0;
}

