/*#include<stdio.h>
#include<math.h>
int main(){
	int n;
	scanf("%d",&n);
	printf("%d ",n);
	int k,l;
	l=n;
	k=n*n;
	int i;
	for(i=0;l>0;i++){
		l/=10;
	}
	int j=i;
	int y=i;
	for(;j<=0;j--){
		k/=10;
	}
	for(;y<=0;y--){
		k*=10;
	}
	if((k+n)==(n*n)){
		printf("1");
	}
	else{
		printf("0");
	}
	return 0;
}*/
#include <stdio.h>

int tonggou(int n) {
    int square = n * n;
    while (n > 0) {
        if (n % 10 != square % 10) {
            return 0;
        }
        n /= 10;
        square /= 10;
    }
    return 1;
}

int main() {
    int n;
    scanf("%d", &n);
    int result = tonggou(n);
    printf("%d %d\n", n, result);
    return 0;
}

