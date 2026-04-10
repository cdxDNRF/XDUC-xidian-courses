#include <stdio.h>

int main() {
    int n;
    int sequence[100];  // 输入序列，n < 100
    int odd[100], even[100]; // 存储奇数位置和偶数位置的元素
    int odd_index = 0, even_index = 0;

    // 输入序列
    scanf("%d", &n); // 读取序列长度
    for (int i = 0; i < n; i++) {
        scanf("%d", &sequence[i]);
        if ((i + 1) % 2 == 1) {  // 奇数位置（从 1 开始计数）
            odd[odd_index++] = sequence[i];
        } else {  // 偶数位置
            even[even_index++] = sequence[i];
        }
    }

    // 输出新序列
    for (int i = 0; i < odd_index; i++) {
        printf("%d", odd[i]);
        if (i < odd_index - 1 || even_index > 0) {
            printf(" "); // 输出间隔
        }
    }
    for (int i = 0; i < even_index; i++) {
        printf("%d", even[i]);
        if (i < even_index - 1) {
            printf(" "); // 输出间隔
        }
    }

    printf("\n");
    return 0;
}

