#include<stdio.h>
#define pi 3.1415926
int main(){
	int n,m;
	scanf("%d %d",&n,&m);
	float N = n/2.0/10.0;
	float M = m/2.0/10.0;
	float NN = (4.0/3.0)*pi*N*N*N*7.86;
	float MM = (4.0/3.0)*pi*M*M*M*19.3;
	printf("%.3f %.3f\n",NN,MM);
	return 0;
	
	
	
	
}
