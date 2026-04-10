#include<stdio.h>
int add(int num)
{
	int sum=0;
	while(num>0){
		sum+=num%10;
		num/=10;
		
		
	}
	
	return sum;
}
int main(){
	int n,m[1000],k[1000];
	scanf("%d",&n);
	for(int i=0;i<n;i++){
		scanf("%d",&m[i]);
		k[i]=add(m[i]);
}
for(int i=0;i<n;i++){

	for(int j=i+1;j<n;j++){
		if(k[i]<k[j]||(k[i]==k[j]&&m[i]>m[j]))
		{
			int t=k[i];
			k[i]=k[j];
			k[j]=t;
			
			t=m[i];
			m[i]=m[j];
			m[j]=t;
		}
		
	}
}
	
	for(int i=0;i<n;i++){
		
		printf("%d %d\n",m[i],k[i]);
	}
	return 0;
}
