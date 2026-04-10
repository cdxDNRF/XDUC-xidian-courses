#include <stdio.h>

int main() {
	int n;
	float m[1000], max = -1000.0, min = 1000.0;
	scanf("%d", &n);
	for (int i = 0; i < n; i++) {
		scanf("%lf", &m[i]);
	}
	for (int i = 1; i < n; i++) {
		float k = m[i + 1] - m[i];
		if (k > max)
			max = k;
		if (k < min)
			min = k;
	}
	printf("%.2lf %.2lf", max, min);

	return 0;
}