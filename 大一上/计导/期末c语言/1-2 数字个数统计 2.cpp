#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);
    
    int oddCount = 0, evenCount = 0, divisibleBy4NotBy3Count = 0;
    
    for (int i = n; i <= n * n; i++) {
        if (i % 2 == 1) {
            oddCount++;
        } else {
            evenCount++;
        }
        if (i % 4 == 0 && i % 3 != 0) {
            divisibleBy4NotBy3Count++;
        }
    }
    
    printf("%d %d %d\n", oddCount, evenCount, divisibleBy4NotBy3Count);
    printf("%d", oddCount + evenCount > evenCount + divisibleBy4NotBy3Count ? oddCount + evenCount : evenCount + divisibleBy4NotBy3Count);
    
    return 0;
}

