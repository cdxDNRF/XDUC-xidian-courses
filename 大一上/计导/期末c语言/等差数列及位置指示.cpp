#include<stdio.h>

typedef struct   //定义结构体，元素data存放数据，index存放原始序号 
{
    int data;
    int index;
}cpxdata;

void sort(cpxdata a[],int n)        //递增排序 
{
    int i,j;
    cpxdata temp;
    for(i=0;i<n;i++)
    {
        for(j=i+1;j<n;j++)
        {
            if(a[i].data>a[j].data)
            {
                temp = a[i];
                a[i] = a[j];
                a[j] = temp;
            }
        }
    }
}

int samediff(cpxdata a[],int n)   //判断是否是等差数列，是返回1，否返回0 
{
    int i,diff = a[1].data - a[0].data;
    for(i=2;i<n;i++) 
    {
        if(a[i].data - a[i-1].data!=diff)
            return 0;
    }
    return 1;
} 



int main()
{
    int n,i,max=-32768,min=32767,diff;
    cpxdata d[100];
    
    
    scanf("%d",&n);
    
    for(i=0;i<n;i++)
    {
        scanf("%d",&d[i].data);
        d[i].index = i+1;
    }
    
    sort(d,n);  //增序排列
    
    if(samediff(d,n)) //判断是否是等差数列，是 
    {
        for(i=0;i<n;i++)
            printf("%d ",d[i].index);        
    } 
    else   // 不是
    {
        for(i=1;i<n;i++)   //求最大间隔和最小间隔 
        {
            diff = d[i].data - d[i-1].data;
            if(diff>max)
                max = diff;
            if(diff<min)
                min = diff;
        }
        printf("%d %d",max,min);
    } 
    
    return 0;     
}
