//给定N个不同的整数，要求对这N个整数按如下规则排序并输出。
//规则一：所有的偶数排在奇数前面。
//规则二：在规则一的前提下按照从大到小的顺序排序。 
 
#include<stdio.h>

int compare(int a, int b)
{
	if(a%2==0&&b%2!=0)
		return 1;
	else if(a%2!=0&&b%2==0)
		return -1;
	else
		return a-b;	
}

int main()
{
	int data[100], n, i, j, maxindex;
	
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
			if(compare(data[j],data[maxindex])>0)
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
	
	for(i=0;i<n;i++)
	{
		printf("%d ",data[i]);
	}
	

	
	return 0;
}
