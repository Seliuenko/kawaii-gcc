// 期望: use of deleted function
struct D { D(const D&) = delete; };
int main() { D a; D b(a); return 0; }
