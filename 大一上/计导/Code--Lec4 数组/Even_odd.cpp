//给定N个不同的整数，要求对这N个整数按如下规则排序并输出。
//规则一：所有的偶数排在奇数前面。
//规则二：在规则一的前提下按照从大到小的顺序排序。 
 
#include<stdio.h>

int main()
{
	int odd[100], even[100], data[100], n, i, j, maxindex, numeven, numodd;
	
	scanf("%d",&n);
	
	for(i=0;i<n;i++)
	{
		scanf("%d",&data[i]);
	}
	
	//排序 
	for(i=0;i<n-1;i++)
	{	
		maxindex = i;
		for(j=i+1;j<n;j++)
		{
			if(data[j]>data[maxindex])
				maxindex = j;
		}
		if(maxindex!=i)
		{
			int temp;
			temp = data[i];
			data[i] = data[maxindex];
			data[maxindex] = temp;
		}
	} 
	
	//分为奇偶 
	numeven = 0;
	numodd = 0;
	for(i=0;i<n;i++)
	{
		if(data[i]%2==0)
		{
			odd[numodd] = data[i];
			numodd++;			
		}
		else
		{
			even[numeven] = data[i];
			numeven++;			
		}
		
	}
	
	for(i=0;i<numodd;i++)
	{
		printf("%d ",odd[i]);
	}
	
	for(i=0;i<numeven;i++)
	{
		printf("%d ",even[i]);
	}
	
	return 0;
}
