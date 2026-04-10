#include<stdio.h>
int main(){
	int n;
	int a[100],b[100];
	scanf("%d",&n);
	for(int i=0;i<(2*n);i++){
		scanf("%d",&a[i]);
	}
	for(int j=0;j<(2*n);j+=2){
		if(((a[j]-4)*(a[j]-4)+(a[j+1]-4)*(a[j+1]-4))<((a[j]+4)*(a[j]+4)+(a[j+1]+4)*(a[j+1]+4)))
	{
		printf("1 ");
	}
	else printf("2 ");
	}
	return 0;
}
/*int main(){
	int n,a[1000];
	scanf("%d",&n);
	for(int i=0;i<n;i++){
		scanf("%d",&a[i]);
	}
	for(int j=0;j<n;j++){

	printf("%d",a[j]);
}
return 0;}*/
