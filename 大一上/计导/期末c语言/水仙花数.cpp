#include<stdio.h>
#include<math.h> 
int function(int a,int b){
	int c=0,t,i;
	if(a>b){
		t=a;
		a=b;
		b=t;
	}
	for( i=a;i<=b;i++){
		int k=i;
		int sum=0;
		int h=0;
		for(;k>0;){
			k=k/10;
			h++;
		} 
		k=i;
		for(;k>0;){
			if(h==3){
				sum+=(k%10)*(k%10)*(k%10);
			}
			else if(h==4){
				sum+=(k%10)*(k%10)*(k%10)*(k%10); 
			}
			//sum+=pow(k%10,h);
			k=k/10; 
		}
		if(sum==i){
			c++;
		}
	}
	return c;
} 
int main(){
	int a,b,c;
	scanf("%d %d",&a,&b);
	c=function(a,b);
	printf("%d",c);
	return 0;
	
}
