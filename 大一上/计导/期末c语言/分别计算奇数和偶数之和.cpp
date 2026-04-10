#include <stdio.h>

void calculateOddEvenSum(int n) {
    int oddSum = 0;
    int evenSum = 0;
    for (int i = 1; i <= n; i++) {
        if (i % 2 == 0) {
            evenSum += i;
        } else {
            oddSum += i;
        }
    }
    printf("%d %d\n", oddSum, evenSum);
}

int main() {
    int n;
    scanf("%d", &n);
    calculateOddEvenSum(n);
    return 0;
}

