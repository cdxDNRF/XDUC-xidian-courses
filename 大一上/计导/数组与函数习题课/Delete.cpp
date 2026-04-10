#include<stdio.h> 

int DeleteRepeatedInts(int a[],int n)
{
	int b[10000],i,j,num;
	
	b[0] = a[0];
	num = 1;
	
	for(i=1;i<n;i++)    //依次判断a中的每个元素是否在b中出现 
	{
		for(j=0;j<num;j++)    //判断a[i]和b中的每个元素是否相同 
		{
			if(a[i]==b[j])     // 相同则跳出循环 
				break;
		}
		if(j==num)            // 没有相同的则将a[i]存入b数组中 
		{
			b[num] = a[i];
			num++;
		}
	}
	
	for(i=0;i<num;i++)
	{
		a[i] = b[i];
	}
	return num;
}



int main()
{
	int n,a[1000],num;
	scanf("%d",&n);
	
	for(int i=0;i<n;i++)
		scanf("%d",&a[i]);
		
	num = DeleteRepeatedInts(a,n);

	for(int i=0;i<num;i++)
		printf("%d ",a[i]);

	return 0;	
}
