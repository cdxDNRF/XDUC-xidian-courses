//有一行文字（不超过80个字符）。要求分别统计出其中英文大写字母、小写字母、数字的个数。 

#include<stdio.h>
#include<string.h>
 
int main()
{
	int num_A=0, num_a=0, num_1=0, num_len;
	char str[81]={0};
	
	gets(str);
	
	num_len = strlen(str);
	
	for(int i=0;i<num_len;i++)
	{
		if(str[i]>='A'&&str[i]<='Z')
			num_A++;
		if(str[i]>='a'&&str[i]<='z')
			num_a++;			
		if(str[i]>='0'&&str[i]<='9')
			num_1++;
	}

	printf("大写字母个数为：%d，小写字母个数为：%d，数字个数为：%d",num_A,num_a,num_1);
		
	return 0;
}
