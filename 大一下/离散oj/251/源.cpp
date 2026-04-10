#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>

#define MAX_NODES 100

// 函数声明
void dfs(int node, int n, int adjMatrix[MAX_NODES][MAX_NODES], int visited[MAX_NODES]);

int main() {
    int n, m;
    int adjMatrix[MAX_NODES][MAX_NODES] = { 0 };
    int visited[MAX_NODES] = { 0 };
    int root;

    // 读取顶点数和边数
    scanf("%d %d", &n, &m);

    // 读取邻接矩阵
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            scanf("%d", &adjMatrix[i][j]);
        }
    }

    // 读取指定的根节点
    scanf("%d", &root);
    root--; // 因为输入的是1到n，我们要转成0到n-1

    // 输出以指定节点为根的子树
    dfs(root, n, adjMatrix, visited);

    return 0;
}

void dfs(int node, int n, int adjMatrix[MAX_NODES][MAX_NODES], int visited[MAX_NODES]) {
    // 标记当前节点为已访问
    visited[node] = 1;

    // 输出当前节点
    printf("%d ", node + 1);

    // 遍历所有相邻节点
    for (int i = 0; i < n; i++) {
        if (adjMatrix[node][i] == 1 && !visited[i]) {
            printf("(%d,%d) ", node + 1, i + 1);
            dfs(i, n, adjMatrix, visited);
        }
    }
}
