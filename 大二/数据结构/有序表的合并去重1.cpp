#include <stdio.h>

int main() {
    int a, b;
    int L1[100], L2[100], result[200];
    int i, j, k;

    // 输入线性表长度和内容
    scanf("%d %d", &a, &b);
    for (i = 0; i < a; i++) {
        scanf("%d", &L1[i]);
    }
    for (j = 0; j < b; j++) {
        scanf("%d", &L2[j]);
    }

    // 双指针合并
    i = 0, j = 0, k = 0; // 初始化指针
    while (i < a && j < b) {
        if (L1[i] < L2[j]) {
            result[k++] = L1[i++];
        } else if (L1[i] > L2[j]) {
            result[k++] = L2[j++];
        } else {
            result[k++] = L1[i];
            i++;
            j++;
        }
    }

    // 处理剩余元素
    while (i < a) {
        result[k++] = L1[i++];
    }
    while (j < b) {
        result[k++] = L2[j++];
    }

    // 输出结果
    for (i = 0; i < k; i++) {
        if (i > 0) {
            printf(" ");
        }
        printf("%d", result[i]);
    }
    printf("\n");

    return 0;
}

