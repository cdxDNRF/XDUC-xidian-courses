//编制一个函数ucos，利用下式计算给定实数x的近似余弦函数值，直到最后一项的绝对值小于10-6. 

#include<stdio.h>
#include<math.h>

double fact(int n)
{
	int i;
	double result=1;
	for(i=2;i<=n;i++)
	{
		result = result*i;
	}
	return result;
}

double ucos(double x)
{
	double sum=0,a=1,i=1;
	while(fabs(a)>1e-6)
	{
		a = pow(-1,i+1)*pow(x,2*i-2)/fact(2*(i-1)); 
		sum +=a;
		i++;
	}
	return sum;
} 

int main()
{
	double x;
	scanf("%lf",&x);
	printf("ucos（%.2f）=%f",x,ucos(x));
	return 0;
}
