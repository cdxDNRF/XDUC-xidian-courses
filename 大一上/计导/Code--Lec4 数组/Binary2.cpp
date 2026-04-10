#include<stdio.h>
int main()
{
	int i, b[32] = {0};
	long n;
		
	scanf("%d",&n);
	
	i = 31;	
	while (n != 0) 
	{
    	b[i] = n % 2;  i--;   
    	n = n / 2;
	}
	
	for(++i; i < 32; i++) 
   		printf("%d", b[i]); 
   		
	return 0;
}
