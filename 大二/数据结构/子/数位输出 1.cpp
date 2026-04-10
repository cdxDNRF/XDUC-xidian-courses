#include<stdio.h>
int main(){
	char mun[6];
	scanf("%s", mun);
	for(int i = 0;i<5;i++){
		printf("%c ",mun[i]);
	}
	printf("\n");
	return 0;
} 
