#include<stdio.h>
int main(){
	char M;
	for (int i = 0;i<5;i++){
		scanf("%c",&M);
		if(M == '|'){
			i--;
			continue;
		}
		if(M>'A'&&M<'Z'){
			M=M+32;
		}
		printf("%c",M);
	}
	printf("!\n");
	return 0;
} 
