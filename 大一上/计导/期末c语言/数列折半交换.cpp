/*#include<stdio.h>
#include<stdlib.h>
int main(){
	int n;
	scanf("%d",&n);
	int a[1000];
	for(int i=0;i<n;i++){
		scanf("%d",&a[i]);
	}
	int b[1000];
	for(int i=0;i<n;i++){
		b[i]=a[abs(i-n+2)];
	}
	for(int i=0;i<n;i++){
		printf("%d ",b[i]);
	}
	return 0;
} */
#include <stdio.h>

void swap(int* a, int* b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}

int main() { 
    int n;
    scanf("%d", &n);
    int arr[n];
    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }
    
    if (n % 2 == 1) {
        int mid = n / 2;
        for (int i = 0; i < mid; i++) {
            swap(&arr[i], &arr[i + mid + 1]);
        }
    } else {
        for (int i = 0; i < n / 2; i++) {
            swap(&arr[i], &arr[i + n / 2]);
        }
    }
    
    for (int i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }
    
    return 0;
}

