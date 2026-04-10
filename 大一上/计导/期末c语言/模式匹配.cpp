#include<stdio.h>
int main(){
	int n,a[1000];
	scanf("%d",&n);
	for(int i=0;i<n;i++){
		scanf("%d",&a[i]);		
	}
	int c=0;
	for(int j=0;j<n-2;j++){
		if((a[j]==3)&&(a[j+1]==5)&&(a[j+2]==7)){
			c++;
		}
	}
	printf("%d",c);
	return 0;
} 
