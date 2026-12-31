# What are XYZ Files?

After looking at all those columns in a PDB file, here's something a little simpler.

## Example with Alanine Dipeptide

Alanine dipeptide is the amino acid alanine with the ends “capped”. We have an acetyl group on the N-terminal end and an N-methylamide group on the C-terminal end. This way we don't have charged ends.

You can download {download}`ala.xyz <../../static/quickstart/ala.xyz>` or just look at it below. This is how the file starts.

```{literalinclude} ../../static/quickstart/ala.xyz
:language: text
:lines: 1-5
:linenos:
```

1. The first line tells me how many atoms there are (`22`).
2. The second line is for comments. **Yes, that empty line is supposed to be there!!**
3. Starting on line 3, each line has an element and its `x`, `y` and `z` coordinates, in that order.

Simple yeah?

::::{dropdown} Open the entire `ala.xyz` file

```{literalinclude} ../../static/quickstart/ala.xyz
:language: text
:linenos:
:emphasize-lines: 10,11
```

If you downloaded the file, open a [terminal in the folder where you saved it](01terminal.md) and use `less ala.xyz` to see the same thing. Press `q` when you're done.
::::

## So where are the two oxygens?

:::{figure} ../../static/images/quickstart-ala.svg
:width: 100%
:alt: ChimeraX shows all 22 atoms of alanine dipeptide, including the 12 hydrogens. The two red oxygens are labeled 8 and 9 to match the coordinate rows below.
:align: center

See those little white balls in the ChimeraX snapshot? Those are the hydrogens. Start counting atoms at the first carbon in the file. The oxygens are atoms **8 and 9**, which puts them on **lines 10 and 11**. Remember those first two lines?
:::

In this structure the oxygens are **4.86 Å apart**. That's one answer to the question on the [first page](00_overview.md). What happens when the molecule moves around?

## How did I make `ala.xyz`?

I used [IQmol](https://iqmol.org/) to draw the molecule. You can also use it to open the file and rotate the structure yourself.

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/quickstart-iqmol.mp4" type="video/mp4">
    <a href="../../_static/videos/quickstart-iqmol.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I start with carbons, replace a few with nitrogen and oxygen, add the hydrogens and minimize the energy. Then I use File → Save As to save <code>ala.xyz</code>.</figcaption>
</figure>

:::{dropdown} What did you click on in IQmol?

1. Draw the skeleton using carbon atoms first. Ignore the hydrogens for now.
2. Click on the `C` to get the periodic table. Select nitrogen and replace the appropriate carbons. Repeat for oxygen.
3. Check your bonds, then click **Add Hydrogens** and **Minimize Energy**.
4. Save the structure as `ala.xyz`. I saved mine to my Desktop.

Your coordinates may be different from mine. Even rotating the molecule before writing out the coordinates can change the numbers without changing the distance between the oxygens.
:::

There are several variations of the XYZ format. In this basic one, we didn't write down which atoms are bonded, the bond orders or the molecular charge. The program displaying the molecule can guess bonds based on the distances. Check what it drew!

**More notes** · [PDB vs. XYZ](05StructureFiles.md) · [Molecular dynamics](08BasicMD.md) · [Alanine dipeptide tutorial](../04-simulation/simple.md)
