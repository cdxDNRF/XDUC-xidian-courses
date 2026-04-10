#define _CRT_SECURE_NO_WARNINGS //是为了抑制一些编译器的警告
#include <stdio.h>
#include <stdbool.h> //用于输入输出和布尔类型
#define N 100 //定义了最大支持的矩阵尺寸

bool is_reflexive(int n, int matrix[N][N]) {
    for (int i = 0; i < n; i++) {
        if (matrix[i][i] != 1) {
            return false;
        }
    }
    return true;
} //自反：对于所有元素 i， matrix[i][i] 应该是 1

bool is_symmetric(int n, int matrix[N][N]) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (matrix[i][j] != matrix[j][i]) {
                return false;
            }
        }
    }
    return true;
} //对称：对于所有 i 和 j， matrix[i][j] 应该等于 matrix[j][i]

bool is_transitive(int n, int matrix[N][N]) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (matrix[i][j] == 1) {
                for (int k = 0; k < n; k++) {
                    if (matrix[j][k] == 1 && matrix[i][k] != 1) {
                        return false;
                    }
                }
            }
        }
    }
    return true;
} //传递：如果 matrix[i][j] 和 matrix[j][k] 都为 1，那么 matrix[i][k] 也应该是 1

void dfs(int v, bool visited[], int n, int matrix[N][N], int equivalence_class[], int* class_count) {
    visited[v] = true;
    equivalence_class[*class_count] = v;
    (*class_count)++;
    for (int i = 0; i < n; i++) {
        if (matrix[v][i] && !visited[i]) {
            dfs(i, visited, n, matrix, equivalence_class, class_count);
        }
    }
}//使用 DFS 来找到所有属于同一个等价类的元素

void find_equivalence_classes(int n, int matrix[N][N]) {
    bool visited[N] = { false };
    int equivalence_class[N];
    int class_count = 0;
    int equivalence_class_count = 0;//初始化 visited 数组来记录哪些元素已经被访问过。

    for (int i = 0; i < n; i++) {
        if (!visited[i]) {
            dfs(i, visited, n, matrix, equivalence_class, &class_count);
            printf("等价类 %d: ", equivalence_class_count + 1);
            for (int j = 0; j < class_count; j++) {
                printf("%d ", equivalence_class[j] + 1); // 假设集合是从1开始编号
            }
            printf("\n");
            class_count = 0; // 重置等价类计数器
            equivalence_class_count++;
        }
    }
}//对每一个未访问的元素，调用 DFS，找到所有与之等价的元素并打印


int main() {
    int n;
    printf("请输入集合的大小：");
    scanf("%d", &n);
    int matrix[N][N];
    printf("请输入关系矩阵：\n");
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            scanf("%d", &matrix[i][j]);
        } //读取矩阵大小 n 和关系矩阵 matrix
    }

    if (is_reflexive(n, matrix) && is_symmetric(n, matrix) && is_transitive(n, matrix)) {
        printf("给定的关系是等价关系。\n");
        find_equivalence_classes(n, matrix);
    }
    else {
        printf("给定的关系不是等价关系。\n");
    } //检查关系矩阵是否满足自反性、对称性和传递性

    return 0;
}
