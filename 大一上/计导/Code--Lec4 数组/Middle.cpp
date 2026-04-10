//写一个程序，对给定的整数序列排序，然后求排序后序列的中位数。
//（一个有序序列的中位数是序列中间位置上的数，如果该序列长度为偶数，则中位数取中间两个数的平均值向下取整）


#include<stdio.h>

int main()
{
	int n,i,j,minindex,temp,data[100];
	
	scanf("%d",&n);
	
	for(i=0;i<n;i++)
	{
		scanf("%d",&data[i]);
	}
	
	for(i=0;i<n-1;i++)
	{
		minindex = i;
		
		for(j=i+1;j<n;j++)
		{
			if(data[j]<data[i])
				minindex = j;
		}
		
		if(minindex!=i)
		{
			temp = data[i];
			data[i] = data[minindex];
			data[minindex] = temp;			
		} 
	}
	
	for(i=0;i<n;i++)
	{
		printf("%d ",data[i]);
	}
	
	if(n%2==0)
		printf("%d",(data[n/2]+data[n/2-1])/2);
	else
		printf("%d",data[n/2]);
		
	return 0;
} 
