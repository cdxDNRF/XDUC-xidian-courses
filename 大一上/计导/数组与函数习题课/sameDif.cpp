#include<stdio.h> 

void sort(int a[],int n)     //排序函数 
{
	int i,j,temp,minIndex;
	for(i=0;i<n-1;i++)
	{
		minIndex = i;
		for(j=i+1;j<n;j++)
		{
			if(a[j]<a[minIndex])
				minIndex = j;
		}
		if(minIndex!=i)
		{
			temp = a[i];
			a[i] = a[minIndex];
			a[minIndex] = temp;
		}
	}	
} 

int isSameDif(int a[],int n)  //判断是否等差数列 
{
	int d,i;
	d = a[1] - a[0];
	for(i=2;i<n;i++)
	{
		if(a[i]-a[i-1]!=d)
			return 0;
	}
	return 1;	
} 

int main()
{
	int T,num[10],a[10][100],i,j;
	
	scanf("%d",&T);   //输入测试数据组数 
	
	for(i=0;i<T;i++)  
	{
		scanf("%d",&num[i]);  //输入第i组数据个数，存入num[i]中 
		
		for(j=0;j<num[i];j++)      //输入第i组数据，存入a中的第i行
			scanf("%d",&a[i][j]);									
	}
	
	for(i=0;i<T;i++)  
	{
		sort(a[i],num[i]);	
		
		if(isSameDif(a[i],num[i])==1)
			printf("%d\n",a[i][1]-a[i][0]);
		else
			printf("no\n");			
	}
	
	return 0;	
}
