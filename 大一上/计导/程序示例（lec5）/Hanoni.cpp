
#include <stdio.h>
int MoveHanoi(int n, char x, char y, char z) //把n个圆盘从x柱以z柱为中转移至y柱。	 
{
    if( n == 1 ) //递归结束条件
        printf("1:%c->%c\n",x,y); //将圆盘1从 x 移动到 y
        
    else{
        MoveHanoi(n-1,x,z,y); //递归,将 n – 1 个圆盘从x以 y 为中转移动到z;  
        printf("%d:%c->%c\n",n,x,y); //将圆盘 n 从x 移动到 y
        MoveHanoi(n-1,z,y,x); //递归,将 n - 1个圆盘从 z以x 为中转移动到y; 
    }
}

int main()
{
	int n;
	scanf("%d",&n);

	MoveHanoi(n,'A','B','C');
	

	return 0;
}


