#include <stdio.h>

int main() {
    int m, k;
    scanf("%d %d", &m, &k);
    
    int count1 = 0, count2 = 0, count3 = 0;
    
    for (int n = 1; n <= k; n++) {
        int an;
        if (n == 1) {
            an = 2;
        } else if (n == 2) {
            an = 3;
        } else {
            an = ((n - 1) * (n - 1) + 3 * (n - 2) + 1);
        }
        
        if (an % m == 0) {
            count1++;
        } else if (an % m == 1) {
            count2++;
        } else {
            count3++;
        }
    }
    
    printf("%d %d %d", count1, count2, count3);
    
    return 0;
}

