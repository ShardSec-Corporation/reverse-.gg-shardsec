# Compile samples

```bash
mkdir -p build
gcc -g -O0 samples/source/hello-world.c -o build/hello-debug
gcc -O2 samples/source/hello-world.c -o build/hello-release
```
