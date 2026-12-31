# Python

## wait.... how is 10 minutes still 300 seconds??

Remember the [five minutes I asked for in `job.slurm`](../02-hpc/slurm.md)? How many seconds is that?

Yes, I know you can multiply 5 by 60. Humor me for a second :-)

Open [the first notebook in Google Colab](https://colab.research.google.com/github/van-richard/CodingNotes/blob/gh-pages/_static/python/01-variables.ipynb) or {download}`download it <../../static/python/01-variables.ipynb>` for JupyterLab. You can run the whole thing in your browser with Colab. No need to install anything first!!

In the notebook I put each of these three lines in its own little box, called a **cell**. Click inside the first code cell and press **Shift + Enter** to run it. Do the same for the next two.

```python
minutes = 5
seconds = minutes * 60
print(seconds)
```

I get `300`. The first two lines give my **variables** `minutes` and `seconds` their values. `print()` shows me what I saved in `seconds`.

Now change the `5` to `10`. Run the first cell again, **skip the second one** and run the third one, `print(seconds)`. What did you get??

<figure class="qs-video cli-video python-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/python-cells.mp4" type="video/mp4">
    <a href="../../_static/videos/python-cells.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I'm using JupyterLab here. Watch which cell I run with <kbd>Ctrl</kbd> + <kbd>Enter</kbd>. That lets me stay in the same cell. <kbd>Shift</kbd> + <kbd>Enter</kbd> runs it and moves me to the next one.</figcaption>
</figure>

Still `300`!! I changed `minutes`, but when was the last time I told Python to multiply it by 60?

Run the **second** cell and then `print(seconds)` again. There's my `600`!

(practice)=
## Can I practice Python in Google Colab?

I have five minutes before my next meeting. Can I finish watching two videos, one that's 2 minutes and 15 seconds long and another that's 2 minutes and 50 seconds long?

Try the first three notebooks in order. Before you run a cell, guess what it'll print. Then change something and see if you can break it!! Use **File → Save a copy in Drive** in Colab if you want to keep your changes.

| My question | Open in Colab | Download |
| --- | --- | --- |
| Why does `"5" * 2` give me `55`?? | [1. Variables and strings](https://colab.research.google.com/github/van-richard/CodingNotes/blob/gh-pages/_static/python/01-variables.ipynb) | {download}`Part 1 <../../static/python/01-variables.ipynb>` |
| Which videos are five minutes or less? | [2. Lists, loops and `if`](https://colab.research.google.com/github/van-richard/CodingNotes/blob/gh-pages/_static/python/02-lists-loops.ipynb) | {download}`Part 2 <../../static/python/02-lists-loops.ipynb>` |
| Am I going to be late for my meeting? | [3. Functions and `return`](https://colab.research.google.com/github/van-richard/CodingNotes/blob/gh-pages/_static/python/03-functions.ipynb) | {download}`Part 3 <../../static/python/03-functions.ipynb>` |
| How far apart are those two oxygens? | [4. Optional chemistry exercise](https://colab.research.google.com/github/van-richard/CodingNotes/blob/gh-pages/_static/python/04-two-oxygens.ipynb) | {download}`Part 4 <../../static/python/04-two-oxygens.ipynb>` |

I copied [`ala.xyz` from Quickstart](../00-quickstart/07XYZFiles.md) into that last notebook. You can skip it and come back whenever you're curious how I got 4.86 Å.

:::::{dropdown} I downloaded an .ipynb file.... what do I open it with?
::::{tab-set}
:::{tab-item} Google Colab
Go to [Google Colab](https://colab.research.google.com/), sign in and use **File → Upload notebook** to pick the file you downloaded. You can run all four notebooks without installing Python on your laptop.
:::
:::{tab-item} JupyterLab
If you already have [JupyterLab](python-conda-jupyter.md) installed, open a terminal in the folder where you saved the file. Activate the environment with JupyterLab and type `jupyter lab`. Double-click the notebook in the file browser on the left and choose a Python 3 kernel.
:::
::::
:::::

:::{dropdown} I swear this worked yesterday....
Did you get `NameError: name 'minutes' is not defined`? Run the cell that assigns a value to `minutes` first. You can save the code and even the answers you got yesterday in the notebook. A fresh [kernel](../00-quickstart/04PythonConda.md) still needs to run the code to get those variables back!
:::

## Am I supposed to memorize the next page??

no. I put the [Python examples](python-.md) there so I can look things up too.

| What I need | Where I'd go |
| --- | --- |
| I want to run Python on my laptop | [Miniforge](python-conda.md) and [creating an environment](python-conda-env.md) |
| I installed the package.... why can't Jupyter find it? | [JupyterLab and kernels](python-conda-jupyter.md) |
| I need to make a plot or read a table | [Helpful packages](python-helplist.md) |
| I refuse to type that entire table into Overleaf | [pandas to LaTeX](python-pandas-latextable.md) |
