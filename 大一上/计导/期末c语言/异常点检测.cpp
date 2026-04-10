#include <stdio.h>
#include <math.h>

int main() {
    int n;
    scanf("%d", &n);

    double samples[n];
    for (int i = 0; i < n; i++) {
        scanf("%lf", &samples[i]);
    }

    // 计算均值
    double sum = 0;
    for (int i = 0; i < n; i++) {
        sum += samples[i];
    }
    double mean = sum / n;

    // 计算标准差
    double variance = 0;
    for (int i = 0; i < n; i++) {
        variance += pow(samples[i] - mean, 2);
    }
    double standardDeviation = sqrt(variance / (n-1));

    // 统计异常点个数
    int outlierCount = 0;
    for (int i = 0; i < n; i++) {
        if (samples[i] < mean - 3 * standardDeviation || samples[i] > mean + 3 * standardDeviation) {
            outlierCount++;
        }
    }

    printf("%.4lf %d\n", standardDeviation, outlierCount);

    return 0;
}

