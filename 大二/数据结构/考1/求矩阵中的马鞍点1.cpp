#include<stdio.h>
int main(){
	int n,m;
	scanf("%d %d",&n,&m);
	int num[n][m];
	for(int i=0;i<n;i++){
		for(int j=0;j<m;j++){
			scanf("%d",&num[i][j]);
		}
	}
	int found=0;
	for(int i=0;i<n;i++){
	int hanmin=num[i][0];
	int hanminnum=0;
	for(int j=1;j<m;j++){
		if(hanmin>num[i][j]){
			hanmin=num[i][j];
			hanminnum=j;
		}}
		int liemax=1;
		for(int k=0;k<n;k++){
			if(hanmin<num[k][hanminnum]){
				liemax=0;
				break;
			}
		} 
		
	
		if(liemax){
				found=1;
				printf("%d %d %d\n",i+1,hanminnum+1,hanmin);
			}	
	}
	if(!found){
		printf("NO\n");	
	}
	
	return 0;
}
