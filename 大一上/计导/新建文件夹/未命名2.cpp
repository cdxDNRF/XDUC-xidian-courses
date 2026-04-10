#include<stdio.h>
int add(int n){
	int m;
	if(n/2!=0){
		m=n;
	}
	return m;
}
int adds(int n){
	int m;
	if(n/2==0){
		m=n;
	}
	return m;
	
	
}
int main()
{
int n,m[1000],o[1000],j[1000];
scnaf("%d",&n);
for(int i=0;i<n;i++){
	scanf("%d",m[i]);
}
for(int i=0;i<n;i++)
{
	for(int j=0;j<n;j++){
		if(m[i]/2!=0){
			j[j]=m[i];
			
		}
		else
		o[j]=m[i]; 
	}
}

return 0;
} 
