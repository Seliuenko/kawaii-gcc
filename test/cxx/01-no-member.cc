// 期望: %q#T has no member named %qE
struct A { int x; };
int main() { A a; return a.y; }
