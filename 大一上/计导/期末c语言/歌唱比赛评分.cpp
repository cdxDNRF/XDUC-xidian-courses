#include <stdio.h>

int main() {
    int N, M;
    scanf("%d %d", &N, &M);
    int scores[N];
    for (int i = 0; i < N; i++) {
        scanf("%d", &scores[i]);
    }
    
    // 找出最高分和最低分的位置
    int max_index = 0, min_index = 0;
    for (int i = 1; i < N; i++) {
        if (scores[i] > scores[max_index]) {
            max_index = i;
        }
        if (scores[i] < scores[min_index]) {
            min_index = i;
        }
    }
    
    // 如果组长的分数是最高分或最低分，则将其置为有效分数
    if (M - 1 == max_index) {
        max_index = -1;
    }
    if (M - 1 == min_index) {
        min_index = -1;
    }
    
    // 计算总分
    int total = 0;
    for (int i = 0; i < N; i++) {
        if (i != max_index && i != min_index) {
            total += scores[i];
        }
    }
    
    // 计算平均分并输出
    float average = (float)total / (N - 2);
    printf("%.2f", average);
    
    return 0;
}

