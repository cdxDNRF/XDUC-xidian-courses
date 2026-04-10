#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);  // 读取序列的长度

    int sum = 0;  // 用于存储各位数字之和

    // 处理每个输入的数字
    for (int i = 0; i < n; i++) {
        int num;
        scanf("%d", &num);  // 读取当前的数字

        // 提取当前数字的各位数字并求和
        while (num > 0) {
            sum += num % 10;  // 提取当前数字的个位数字
            num /= 10;  // 去掉当前数字的个位，继续处理剩余部分
        }
    }

    // 输出校验信息（各位数字之和对10取余）
    printf("%d\n", sum % 10);

    return 0;
}

