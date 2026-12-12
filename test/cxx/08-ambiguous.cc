// 期望: call of overloaded ... is ambiguous
void h(long) {}
void h(double) {}
int main() { h(1); return 0; }
