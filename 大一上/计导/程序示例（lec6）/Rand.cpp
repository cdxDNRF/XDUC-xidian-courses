#include<stdio.h>
#include<stdlib.h>
#include<time.h>
void GetRands(int *x,int num)
{
	int i;
	srand(time(0));
	for(i=0;i<num;i++)
		*(x+i) = rand()%50;
}
void outputRands(int *x,int num)
{
	int i;
	for(i=0;i<num;i++)
	{
		printf("%d ",*x);
		x++;
	}
	printf("\n");
}
void GetSum(int *x,int *s,int num)
{
	int i,j=0;
	int sum=0;
	for(i=0;i<num;i++)
	{
		sum += *(x+i);
		if((i+1)%3==0)
		{
			*(s+j) = sum;
			sum = 0;
			j++;
		}
	}
}
int main()
{
	int a[15],sum[5];
	GetRands(a,15);
	outputRands(a,15);
	GetSum(a,sum,15);
	outputRands(sum,5);
	return 0;
}
