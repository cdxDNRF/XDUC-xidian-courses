#include <stdio.h>
#include <string.h>

// 判断长度为 k 的周期是否可以构成字符串
int is_periodic(const char *str, int length, int k) {
    for (int i = 0; i < length; i++) {
        if (str[i] != str[i % k]) {
            return 0; // 不是周期
        }
    }
    return 1; // 是周期
}

int main() {
    char str[81]; // 输入字符串，长度不超过 80
    while (scanf("%s", str) != EOF) {
        int length = strlen(str); // 字符串长度
        int min_period = length; // 初始化为字符串本身的长度

        // 枚举可能的周期长度 k
        for (int k = 1; k <= length; k++) {
            if (length % k == 0 && is_periodic(str, length, k)) {
                min_period = k; // 找到最小周期
                break;
            }
        }

        printf("%d\n", min_period); // 输出最小周期
    }
    return 0;
}

