//写一个程序，找出给定矩阵的马鞍点。
//若一个矩阵中的某元素是其所在行的最小值，并且是其所在列的最大值，则该元素为矩阵的一个马鞍点，如果找到输出对应的行和列，找不到输出“no” 

#include<stdio.h>

int main()
{
	int m,n,i,j,minIndex,count=0;
	
	// 输入 
	scanf("%d %d",&m,&n);
	int a[m][n];	
	for(i=0;i<m;i++)
		for(j=0;j<n;j++)
			scanf("%d",&a[i][j]);
	
	for(i=0;i<m;i++)  
	{
		//找出每行中最小元素的列下标 
		minIndex = 0;
		for(j=1;j<n;j++)
		{
			if(a[i][j]<a[i][minIndex])
				minIndex = j;
		}
		//判断是否为所在列的最大值
		for(j=0;j<m;j++) 
		{
			if(a[j][minIndex]>a[i][minIndex])
				break;
		}
		
		if(j==m)
		{
			count++;
			printf("%d %d",i,minIndex);
		}
	} 
	
	if(count==0)
		printf("No!");
	
	return 0;
}
