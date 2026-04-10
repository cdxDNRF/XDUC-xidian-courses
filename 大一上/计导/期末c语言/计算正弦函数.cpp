#include<stdio.h>
#include<math.h>
int jiechen(int a){
	int sum=1;
	for(int i=1;i<=a;i++){
		sum*=i;
	}
	return sum;
}
int main(){
	double n,x;
	scanf("%lf %lf",&n,&x);
	double k;
	k=sin(x);
	printf("%.4lf",k);
	
	
	return 0;
} 
