#define _CRT_SECURE_NO_WARNINGS
#include<iostream>
#include<stdio.h>
using namespace std;
int td(int a[50][50], int n)
{
	int i, j, k;
	for (i = 0; i < n; i++)
	{
		for (j = 0; j < n; j++)//二重数组遍历关系矩阵
		{
			if (a[i][j] == 1)//如果第i行j列的元素是1
			{
				for (k = 0; k < n; k++)//开始搜索第j行为1的元素
				{
					if (a[j][k] == 1)
					{
						if (a[i][k] != 1)
							return 0;//如果存在这种情况：第i行第j
						//列和第j行第k列的元素均为1，但是第i行第k列的元素不为1，则不具有传递性
					}
				}
			}
		}
	}
	return 1;
}
int main()
{
	int n, i, j;
	int a[50][50];
	cout << "请输入n维矩阵：" << endl;
	cin >> n;
	cout << "请输入矩阵：" << endl;
	for (i = 0; i < n; i++)
	{
		for (j = 0; j < n; j++)
		{
			cin >> a[i][j];
		}
	}
	int s = 0;
	int r = 0;
	for (i = 0; i < n; i++)
	{
		if (a[i][i] == 1)
		{
			s++;
		}
	}
	if (s == n)
	{
		cout << "R具有自反性" << endl;
		r++;
	}
	s = 0;
	for (i = 0; i < n; i++)
	{
		for (j = 0; j < n; j++)
		{
			if (a[i][j] == a[j][i])
			{
				s++;
			}
		}
	}
	if (s == n * n)
	{
		cout << "R具有对称性" << endl;
		r++;
	}
	if (td(a, n))
	{
		cout << "R具有传递性" << endl;
		r++;
	}
	if (r == 3)
	{
		cout << "R在A上是等价的" << endl;
	}
	return 0;
}