//写一个程序将字符串转换为整数，例如将字符串“12345”转换为整数12345

#include<stdio.h>

 int main()
 {
 	char s[] = "12345";
 	int i,num=0,base=10;

 	for(i=0;s[i];i++)
 		num = num*base+(s[i]-'0');
 	
 	printf("%d",num);
 	
 	return 0;
 }
 

