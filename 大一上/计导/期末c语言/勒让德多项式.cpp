#include <stdio.h>
int main(){
	int n;
	double x;
	scanf("%d %lf",&n,&x);
	double sum=0,p0=1.0,p1=x,p2;
	for(int i=2;i<=n;i++){
		p2=((2*i-1)*x*p1-(i-1)*p0)/i;
		sum+=p2;
		p0=p1;
		p1=p2;
		
		
		
	}
	printf("%.4lf",sum+x);
	
	return 0;
}
