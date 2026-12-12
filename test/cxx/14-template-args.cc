// 期望: missing template arguments
template <class T> struct Box { T v; };
int main() { Box b; return 0; }
