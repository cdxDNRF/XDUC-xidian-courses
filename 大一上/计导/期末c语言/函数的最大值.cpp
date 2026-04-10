#include<stdio.h>
int main(){
	double a;
	scanf("%lf",&a);
	double max=0,f;
	for(double i=0;i<=10;i+=0.0001){
		f=-i*i*i+a*i*i;
		if(f>max){
			max=f;
		}
	}
	printf("%.2lf",max);
	return 0;
} 
