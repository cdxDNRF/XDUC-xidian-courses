#include<stdio.h>
#include<math.h>
int main(){
	int n;
	scanf("%d",&n);
	int m;
	m=pow(2,n)-1;
	int k;
	for(int i=2;i<m;i++){
		if(m%i==0){
			k=0;
			break;
		}
		else k=1; 
	}
	printf("%d %d",m,k);
	return 0;
} 
