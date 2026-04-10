#include<stdio.h>
int main(){
	char z[100];
	gets(z);
	for(int i=0;z[i]!='\0';i++){
		char a;
		for(int j=i+1;z[j]!='\0';j++){
			if(z[j]<z[i])
			{
				a=z[j];
				z[j]=z[i];
				z[i]=a;
			}
		}
		
	}
	puts(z);
	return 0;
} 
