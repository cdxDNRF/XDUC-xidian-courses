#include<stdio.h>
int main()
{
	int i,data[8];
	printf("请输入8个整数：");
	for(i=0; i<8; i++)  
		scanf("%d",&data[i]);
	for(i=7; i>=0; i--)  
		printf("%d ",data[i]);
	return 0;
}

