#include<stdio.h>
int main(){
	int m,n,q,f;
	scanf("%d %d %d %d",&m,&n,&q,&f);
	int Q,F;
	Q = m/n;
	F = m%n;
	if(Q==q&&F==f){
		printf("yes");
	}
	else{
		printf("%d %d",Q,F);
	}
	return 0;
} 

