#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);
    
    int arr[n];
    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }
    
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        for (; j >= 0 && arr[j] > key; j--) {
            arr[j + 1] = arr[j];
        }
        arr[j + 1] = key;
    }
    
    int m;
    scanf("%d", &m);
    
    int index = 0;
    for (int i = 0; i < n; i++) {
        if (arr[i] > m) {
            index = i;
            break;
        }
    }
    
    for (int i = n; i > index; i--) {
        arr[i] = arr[i - 1];
    }
    arr[index] = m;
    n++;
    
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    
    return 0;
}

