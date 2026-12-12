// 期望: %qD is private within this context
class C { int secret; };
int main() { C c; return c.secret; }
