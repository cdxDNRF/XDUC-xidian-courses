//回文是从前向后和从后向前读起来都一样的句子。例如"amanaplanacanalpanama",写一个函数，它能够判断一个字符串是否为一个回文。
#include<stdio.h>
#include<string.h>

int main()
{
	char str[100];
	  
    //输入字符串 
	gets(str);
	
	//记录字符串首尾位置 
	int i=0,j=strlen(str)-1; 
	
	//判断回文
	while(i<j && str[i++]==str[j--]) ;
	
	if(i>=j) 
		printf("Yes!");
	else
		printf("No!"); 
		 
	return 0;
}

