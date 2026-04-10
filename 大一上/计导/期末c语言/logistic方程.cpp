#include<stdio.h>
#include<math.h>
int main(){
	double x[1000],r;
	scanf("%lf %lf",&x[0],&r);
	int i,k=0,j;
	double p;
	for(i=1;i<1000;i++){
		x[i]=r*x[i-1]*(1-x[i-1]);
		p=fabs(x[i]-x[i-1]);
		if(p<0.00001){
			k=1;
			j=i;
			break;
		}
		j=i;
	}
	printf("%.4lf %d",x[j],k);

	return 0;
} 
