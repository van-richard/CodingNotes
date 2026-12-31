# How to install AutoDock-GPU on Apple silicon

:::{index} ! AutoDock-GPU
:::

```bash
command -v vina_gpu
vina_gpu --help
```

Wait.... why did I call it `vina_gpu`??

That's the shortcut I made on my M2 Pro Mac for **AutoDock-GPU v1.6**. I also have notes on [AutoDock Vina](../../03-python/python-conda-autodockvina.md), which is a different program. Check what your shortcut points to before using my commands!!

(more-autodock-run)=
## Example run command

From the folder with my AutoDock grid maps and ligand, I'd use

```bash
vina_gpu \
    --ffile receptor.maps.fld \
    --lfile ligand.pdbqt \
    --nrun 20
```

| [Option](https://github.com/forlilab/AutoDock-GPU#usage) | What I give it |
| --- | --- |
| `--ffile` or `-M` | The grid map descriptor (`.maps.fld`). Keep the map files it references with it! |
| `--lfile` or `-L` | My ligand in PDBQT format |
| `--nrun` or `-n` | Number of docking runs |

## Install Homebrew if needed

Here's what I used for the **OpenCL/OpenMP** build on Apple silicon. If `brew` is missing, follow the [Homebrew installation instructions](https://brew.sh/) first.

```bash
brew --version
brew --prefix
```

On my Mac the prefix is `/opt/homebrew`.

## Install the required OpenMP runtime

```bash
brew install llvm libomp
ls -l /opt/homebrew/opt/llvm/lib/libomp.dylib
```

That last line checks the exact path my executable looked for. If the library is missing, see {ref}`Troubleshooting <more-autodock-errors>` below.

## Download the Apple silicon AutoDock-GPU binary

The [v1.6 release](https://github.com/forlilab/AutoDock-GPU/releases/tag/v1.6) has several downloads. Here's the filename I keep forgetting....

```text
adgpu-v1.6_omp_macos_aarch64_ocl_128wi
```

I picked `aarch64` for Apple silicon and `omp_macos` for the OpenMP build. I'm assuming the file went to Downloads. Run the next few commands in the same terminal.

```bash
binary=adgpu-v1.6_omp_macos_aarch64_ocl_128wi
ls -l "$HOME/Downloads/$binary"
```

## Create a program directory for AutoDock-GPU

```bash
mkdir -p "$HOME/Programs/autodock" "$HOME/Programs/bin"
```

## Move the downloaded binary into place

```bash
mv -i "$HOME/Downloads/$binary" "$HOME/Programs/autodock/"
chmod u+x "$HOME/Programs/autodock/$binary"
```

The `-i` asks before overwriting an existing file. If I already have a copy, I check which one I'm keeping before going any further.

## Create a convenient command-line symlink

Do I want to type that entire filename every time I run a calculation? Absolutely not.

```bash
ln -s "../autodock/$binary" "$HOME/Programs/bin/vina_gpu"
ls -l "$HOME/Programs/bin/vina_gpu"
```

The relative path starts in `~/Programs/bin`, where the link lives. If `vina_gpu` already exists, check where it points before changing anything.

## Add `$HOME/Programs/bin` to your PATH

If it's missing, add this line once to `~/.zshrc` for Zsh or your [Bash startup file](../../01-commandline/bash/bash-startup.md) for Bash.

```bash
export PATH="$HOME/Programs/bin:$PATH"
```

I can also type that line directly in my terminal to try it out.

## Test the installation

```bash
command -v vina_gpu
vina_gpu --help
```

I expect the first line to give me `/Users/YOUR_USERNAME/Programs/bin/vina_gpu` with my username. The second should print the AutoDock-GPU options. Now I can try the {ref}`example run <more-autodock-run>`.

(more-autodock-errors)=
## Troubleshooting

(error-library-not-loaded-opt-homebrew-opt-llvm-lib-libomp-dylib)=
:::{dropdown} Library not loaded.... where's libomp.dylib?

```bash
brew --prefix llvm
brew --prefix libomp
ls -l "$(brew --prefix llvm)/lib/libomp.dylib"
ls -l "$(brew --prefix libomp)/lib/libomp.dylib"
```

Having `libomp.dylib` somewhere on my Mac doesn't mean the executable can find it! Compare the paths with the one in the error message. Check the [LLVM](https://formulae.brew.sh/formula/llvm) and [libomp](https://formulae.brew.sh/formula/libomp) installations. If the expected path is unavailable, the release also includes a macOS build without OpenMP.
:::

(error-permission-denied)=
:::{dropdown} Permission denied

Check the link and its target. Did I forget to make the downloaded file executable?

```bash
ls -l "$HOME/Programs/bin/vina_gpu"
ls -l "$HOME/Programs/autodock/adgpu-v1.6_omp_macos_aarch64_ocl_128wi"
```

For the verified binary, see the `chmod u+x` command above.
:::

(error-macos-says-the-file-cannot-be-opened)=
:::{dropdown} macOS says the file cannot be opened

Check where you downloaded the file and read [Apple's explanation of the warning](https://support.apple.com/en-us/102445). If you can't verify the download or macOS reports malware, stop there.
:::

(check-what-libraries-the-binary-needs)=
:::{dropdown} Check what libraries the binary needs

```bash
otool -L "$HOME/Programs/bin/vina_gpu"
otool -L "$HOME/Programs/bin/vina_gpu" | grep omp
```
:::

## Final installed layout

```text
$HOME/Programs/
├── autodock/
│   └── adgpu-v1.6_omp_macos_aarch64_ocl_128wi
└── bin/
    └── vina_gpu -> ../autodock/adgpu-v1.6_omp_macos_aarch64_ocl_128wi
```
