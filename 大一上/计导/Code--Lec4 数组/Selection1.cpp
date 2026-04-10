/*第一趟在n个元素中选取最小元素，与第一个元素交换位置；第二趟在n-1个元素中选取最小元素，与第二个元素交换位置；
第i趟在n-i+1个元素中选取最小元素，与第i个元素交换位置，…，一直到剩下的数只有一个为止。*/

#include<stdio.h>

int main()
{
	int data[8],i,j,minIndex,temp;
	
	for(i=0;i<8;i++)
		scanf("%d",&data[i]);	
		
	for(i=0;i<8;i++)
	{
		minIndex = i;
		
		for(j=i+1;j<8;j++)
		{
			if(data[minIndex]>data[j])
				minIndex = j;			
		}
		
		if(minIndex!=i)
		{
			temp = data[i];
			data[i] = data[minIndex];
			data[minIndex] = temp;			
		}
				
	}
	
	for(i=0;i<8;i++)
	{
		printf("%d ", data[i]);
	}	

	return 0;
} 
