#include<stdio.h>
int main(){
		int n;
		scanf("%d",&n);
		int num[n];
		for(int i = 0;i<n;i++){
			scanf("%d",&num[i]); 
		}
		for(int i = 0;i<n;i+=2){
			printf("%d",num[i]);
		}
		for(int i = 1;i<n;i+=2){
			printf("%d",num[i]);
		}
	return 0;
}
