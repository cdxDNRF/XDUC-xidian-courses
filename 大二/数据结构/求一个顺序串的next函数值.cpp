#include <stdio.h>
#include <string.h>

void computeNext(int n, char str[], int next[]) {
    int i = 1, j = 0; 
    next[0] = -1; // 初始化第一个位置的 next 值
    while (i < n) {
        if (j == -1 || str[i] == str[j]) {
            i++;
            j++;
            next[i] = j; // 如果匹配，更新 next 值
        } else {
            j = next[j]; // 如果不匹配，回溯到前一个部分匹配位置
        }
    }
}

int main() {
    int n;
    printf("请输入顺序串的长度 n：");
    scanf("%d", &n);
    
    char str[n + 1]; // +1 是为了存储终止符 '\0'
    int next[n + 1]; // 存储 next 数组
    
    printf("请输入顺序串（以空格分隔）：");
    for (int i = 0; i < n; i++) {
        scanf(" %c", &str[i]);
    }
    str[n] = '\0'; // 确保字符串以 '\0' 结束
    
    computeNext(n, str, next);
    
    printf("next 值为：");
    for (int i = 1; i <= n; i++) {
        printf("%d ", next[i - 1]);
    }
    printf("\n");
    
    return 0;
}

