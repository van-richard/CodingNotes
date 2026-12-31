(manging-multiple-compiler-versions)=
# Switching GCC versions on Linux

:::{index} ! GCC versions, ! switch compilers
:::

## I only need GCC 11 for this one program....

On Ubuntu 22.04, I had GCC 9, 10 and 11 on the same computer. Here's how I'd pick GCC 11 for a new CMake build. I'm in the source folder with `CMakeLists.txt`.

```bash
gcc-11 --version
g++-11 --version
CC=gcc-11 CXX=g++-11 cmake -S . -B build-gcc11
```

[`CC`](https://cmake.org/cmake/help/latest/envvar/CC.html) selects the C compiler and [`CXX`](https://cmake.org/cmake/help/latest/envvar/CXX.html) selects the C++ compiler. Here I'm setting them for just that one command. I can still type `gcc --version` and get the same default version I had before!

To see what CMake actually picked for a project using both languages, I check

```bash
grep -E '^CMAKE_(C|CXX)_COMPILER:' build-gcc11/CMakeCache.txt
```

## Why is it still using the old compiler??

CMake remembers the compilers from the first configuration. I like to use a separate build directory for each version. Saves me from trying to remember which one I used 6 months ago.

```bash
CC=gcc-9 CXX=g++-9 cmake -S . -B build-gcc9
```

On a supercomputer, I'd check the available [compiler modules](../02-hpc/module-overview.md) first.

:::{dropdown} Installing multiple GCC versions on Ubuntu 22.04

On an Ubuntu machine I administer, I can check which versions are available and install the pairs I need. Here's my example with all three.

```bash
apt-cache policy gcc-9 g++-9 gcc-10 g++-10 gcc-11 g++-11
```

```bash
sudo apt-get install gcc-9 g++-9 gcc-10 g++-10 gcc-11 g++-11
```

If a package has no installation candidate, check your Ubuntu release and enabled repositories.
:::

:::{dropdown} What were those update-alternatives commands again?

These are **system-wide** settings. First I check whether an administrator has already set up [`update-alternatives`](https://manpages.ubuntu.com/manpages/jammy/man1/update-alternatives.1.html) for these commands.

```bash
update-alternatives --display gcc
update-alternatives --display g++
```

If I see `no alternatives`, that doesn't mean GCC is missing! Ubuntu can manage the default links through its packages. I'd leave those links alone and use `CC` and `CXX` above.

On a machine I administer with **two existing, independent groups** named `gcc` and `g++`, I can choose the same version for each.

```bash
sudo update-alternatives --config gcc
sudo update-alternatives --config g++
gcc --version
g++ --version
```

Auto mode picks the highest priority in each group. If `g++` is listed as a secondary link under `gcc`, selecting `gcc` already switches both.
:::

**More notes** · [Software modules](../02-hpc/module.md) · [Compile Notes](../04-simulation/amber.md)
