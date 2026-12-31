# My dotfile

Every time I open a file I want to see the line numbers. Am I supposed to type `:set number` every single time??

Try it once inside [Vim](vi.md).

```vim
:set number
```

Now quit Vim and open it again. Where did my numbers go??

If I want Vim to remember a setting, I put it in a text file called `.vimrc` in my home directory. From my **terminal**, I use

```bash
vim ~/.vimrc
```

If you already have a `.vimrc`, take a look at what's in it before changing anything. Here are a few lines I'd start with.

```vim
" Show line numbers
set number

" Color the code according to the type of file I'm editing
syntax on

" Show matches as I type my search
set incsearch
```

Notice there's no `:` in front of `set` in the file. Lines starting with `"` are comments. Save and quit with `Esc`, `:wq` and `Enter`. The next time I start Vim it'll read those settings.

If you use Vim on the supercomputer, it reads the `.vimrc` in your home directory **on the supercomputer**. Same idea as the [Bash dotfiles](../bash/bash-startup.md).

## A few more things in my `.vimrc`

Some of these might drive you crazy. Pick and choose what works for you!!

:::{dropdown} Searching

```vim
set ignorecase
set smartcase
set incsearch
set nohlsearch
set lazyredraw
set magic
set showmatch
set matchtime=2
```

With `ignorecase` and `smartcase`, `/ala` finds both `ala` and `ALA`. If I search for `/ALA`, Vim pays attention to capitalization. `nohlsearch` turns off persistent highlighting after my search.
:::

:::{dropdown} Tabs, indentation and wrapping

```vim
set expandtab
set shiftwidth=4
set tabstop=4
set softtabstop=4
set linebreak
set textwidth=500
set autoindent
set smartindent
set wrap
filetype plugin indent on
set backspace=eol,start,indent
set whichwrap+=<,>,h,l
```

I use spaces for indentation. `wrap` lets a long line continue on the screen. `textwidth` can actually insert a newline while I'm typing, so check this setting if your input file requires one long line.
:::

:::{dropdown} Remember my position and check for changes

```vim
set autoread
augroup my_files
    autocmd!
    autocmd BufReadPost * if line("'\"") > 1 && line("'\"") <= line("$") | execute "normal! g'\"" | endif
    autocmd FocusGained,BufEnter * checktime
augroup END
```

When I open a file again, I like to start on the line where I left off. I also have Vim check whether the file changed outside the editor. `autoread` reloads it automatically if I don't have unsaved edits.

In my older settings I had `set noswapfile` and `set nowritebackup`. Those turn off the swap file and the temporary backup Vim can make while writing. I'd leave the defaults alone when starting out, especially if your SSH connection drops in the middle of editing a file!
:::

:::{dropdown} Spell check, closing brackets and quotes

```vim
nnoremap <leader>ss :setlocal spell!<CR>

inoremap " ""<Left>
inoremap ' ''<Left>
inoremap ( ()<Left>
inoremap [ []<Left>
inoremap { {}<Left>
inoremap {<CR> {<CR>}<Esc>O
inoremap {;<CR> {<CR>};<Esc>O
```

With the default leader key, typing `\ss` in Normal mode toggles spell checking. In Insert mode, if I type `(`, Vim gives me the closing parenthesis too and puts the cursor between them. If you're wondering why my cursor keeps jumping around.... this is probably why.
:::

:::{dropdown} Turn off the bell

```vim
set noerrorbells
set novisualbell
set t_vb=
set timeoutlen=500
if has("gui_macvim")
    autocmd GUIEnter * set visualbell t_vb=
endif
```

The last part is specific to MacVim. `timeoutlen` is how long Vim waits, in milliseconds, for the rest of a key mapping.
:::

**More notes** · [My Vim cheat sheet](vi.md) · [Bash startup files](../bash/bash-startup.md) · [Keep track of changes with Git](../git/git.md)
