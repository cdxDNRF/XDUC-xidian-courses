#include<stdio.h>

int main(){
    int F[40]={1,1}; // F(0)=1, F(1)=1
    int i;
    printf("F (%d)=%d\n", 1, F[0] ); //输出F(i)
    printf("F (%d)=%d\n", 2, F[1] ); //输出F(i)
    
    for(i=2; i<40; i++)
	{
        // i>1时，F(i)=F(i-1)+F(i-2)
        F[i] = F[i-1] + F[i-2];
        printf("F (%d)=%d\n", i+1, F[i] ); //输出F(i)
    }
    return 0;
}

