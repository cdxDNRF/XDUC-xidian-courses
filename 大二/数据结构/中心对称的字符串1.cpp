#include <stdio.h>
#include <string.h>

int main() {
    int n;
    char str[101]; // 字符串长度最多为 100，预留一个空位存放 '\0'

    // 读取输入
    while (scanf("%d", &n) != EOF) {
        scanf("%s", str);

        // 中心对称判断
        int is_symmetric = 1; // 假设是中心对称
        for (int i = 0; i < n / 2; i++) {
            if (str[i] != str[n - i - 1]) {
                is_symmetric = 0; // 不对称
                break;
            }
        }

        // 输出结果
        if (is_symmetric) {
            printf("YES\n");
        } else {
            printf("NO\n");
        }
    }

    return 0;
}

