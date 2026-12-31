# Exploring PDB Files

Let's look at hen egg-white lysozyme, PDB ID [1AKI](https://www.rcsb.org/structure/1AKI). If you open it in ChimeraX you'll see a protein. If you open the exact same file in your terminal you'll see a whole lot of text...

## Viewing the Contents of `1AKI.pdb`

On the [RCSB website](https://www.rcsb.org/), search for `1AKI`. For this example I used **Download Files → PDB Format**. If you're just skimming through, I've included the lines we'll look at below!

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/quickstart-1aki.mp4" type="video/mp4">
    <a href="../../_static/videos/quickstart-1aki.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Here’s the menu I used to download the legacy <code>.pdb</code> file. PDBx/mmCIF contains coordinates too, but the columns look different.</figcaption>
</figure>

:::::{dropdown} Want to open it in your terminal?

I'm assuming your browser saved it in Downloads. Check the filename with `ls` and use the spelling you see, including upper and lowercase letters.

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

```bash
cd ~/Downloads
ls
less 1aki.pdb
```
:::
:::{tab-item} Windows/WSL
:sync: wsl

If you downloaded the file with a Windows browser, replace `van` with your Windows user folder name. Run these in Ubuntu (WSL).

```bash
cd "/mnt/c/Users/van/Downloads"
ls
less 1aki.pdb
```
:::
:::{tab-item} Linux
:sync: linux

```bash
cd ~/Downloads
ls
less 1aki.pdb
```
:::
::::

While you're in `less`, type `/^ATOM` and hit `Enter`. This searches for the first line starting with `ATOM`. Use the arrow keys to scroll, `g` to go to the top, `Shift` + `g` to go to the bottom, and `q` to quit.
:::::

:::{dropdown} Why is there so much stuff before the coordinates?

Here's the beginning of my file. The title tells me what I'm looking at, the source tells me where it came from and `EXPDTA` tells me how they did the experiment.

```text
HEADER    HYDROLASE                               19-MAY-97   1AKI
TITLE     THE STRUCTURE OF THE ORTHORHOMBIC FORM OF HEN EGG-WHITE LYSOZYME AT
TITLE    2 1.5 ANGSTROMS RESOLUTION
COMPND    MOL_ID: 1;
COMPND   2 MOLECULE: LYSOZYME;
COMPND   3 CHAIN: A;
COMPND   4 EC: 3.2.1.17
SOURCE    MOL_ID: 1;
SOURCE   2 ORGANISM_SCIENTIFIC: GALLUS GALLUS;
SOURCE   3 ORGANISM_COMMON: CHICKEN;
SOURCE   4 ORGANISM_TAXID: 9031;
SOURCE   5 CELL: EGG
KEYWDS    HYDROLASE, GLYCOSIDASE
EXPDTA    X-RAY DIFFRACTION
AUTHOR    D.CARTER,J.HE,J.R.RUBLE,B.WRIGHT
REVDAT   3   02-AUG-23 1AKI    1       REMARK
REVDAT   2   24-FEB-09 1AKI    1       VERSN
REVDAT   1   19-NOV-97 1AKI    0
JRNL        AUTH   P.J.ARTYMIUK,C.C.F.BLAKE,D.W.RICE,K.S.WILSON
JRNL        TITL   THE STRUCTURES OF THE MONOCLINIC AND ORTHORHOMBIC FORMS OF
```

Further down you might see `REMARK` (more details), `HELIX` and `SHEET` (secondary structure), and `SSBOND` (disulfide bonds between cysteines).
:::

## What are `ATOM` lines in PDB files?

These are some of the most important lines in the file (*for us anyways...*). Each line gives the position of one atom. Here's the beginning of the first amino acid, lysine (`LYS`).

```text
ATOM      1  N   LYS A   1      35.365  22.342 -11.980  1.00 22.28           N
ATOM      2  CA  LYS A   1      35.892  21.073 -11.427  1.00 21.12           C
ATOM      3  C   LYS A   1      34.741  20.264 -10.844  1.00 16.85           C
ATOM      4  O   LYS A   1      33.945  20.813 -10.081  1.00 18.94           O
```

Look at the second line. Is `CA` calcium??

:::{figure} ../../static/images/quickstart-1aki.svg
:width: 100%
:alt: ChimeraX view of lysine 1 in chain A with 15 modeled white hydrogens. The circled alpha carbon is atom 2 at x 35.892, y 21.073 and z minus 11.427 angstroms.
:align: center

`CA` is the **atom name** for the alpha carbon in this residue. Scroll all the way to the right of that line. The **element** is `C`!
:::

Wait.... where are all the white atoms in the file?? The original `1AKI.pdb` has just 9 `ATOM` lines for this lysine. I used `addh` in ChimeraX on the whole protein before zooming in on residue 1. ChimeraX estimated the positions of those 15 hydrogens.

A **residue** here is one amino acid in the protein. A **chain** is made up of residues. So if someone tells me to look at “lysine 1 in chain A”, I know which group of atoms to look for.

:::{dropdown} Where does one residue end and the next one start?

Look at atoms 9 and 10. The residue changes from lysine (`LYS`) to valine (`VAL`). At atom 17, we're already on phenylalanine (`PHE`). All three belong to chain A.

```text
ATOM      1  N   LYS A   1      35.365  22.342 -11.980  1.00 22.28           N
ATOM      2  CA  LYS A   1      35.892  21.073 -11.427  1.00 21.12           C
ATOM      3  C   LYS A   1      34.741  20.264 -10.844  1.00 16.85           C
ATOM      4  O   LYS A   1      33.945  20.813 -10.081  1.00 18.94           O
ATOM      5  CB  LYS A   1      36.872  21.435 -10.306  1.00 20.78           C
ATOM      6  CG  LYS A   1      37.453  20.248  -9.565  1.00 18.47           C
ATOM      7  CD  LYS A   1      38.688  20.649  -8.775  1.00 20.32           C
ATOM      8  CE  LYS A   1      39.057  19.508  -7.837  1.00 24.76           C
ATOM      9  NZ  LYS A   1      40.423  19.771  -7.299  1.00 28.27           N
ATOM     10  N   VAL A   2      34.739  18.961 -11.042  1.00 19.96           N
ATOM     11  CA  VAL A   2      33.903  17.998 -10.333  1.00 18.10           C
ATOM     12  C   VAL A   2      34.800  17.312  -9.294  1.00 19.39           C
ATOM     13  O   VAL A   2      35.759  16.605  -9.665  1.00 22.14           O
ATOM     14  CB  VAL A   2      33.140  17.034 -11.232  1.00 16.81           C
ATOM     15  CG1 VAL A   2      32.251  16.084 -10.434  1.00 21.92           C
ATOM     16  CG2 VAL A   2      32.294  17.714 -12.290  1.00 19.46           C
ATOM     17  N   PHE A   3      34.491  17.546  -8.038  1.00 19.89           N
ATOM     18  CA  PHE A   3      35.185  16.903  -6.918  1.00 17.43           C
ATOM     19  C   PHE A   3      34.742  15.441  -6.771  1.00 15.70           C
ATOM     20  O   PHE A   3      33.525  15.162  -6.862  1.00 18.52           O
```

The atom serial number and residue number are two different things! Residue numbers can skip, start somewhere other than 1 or repeat in a different chain.
:::

:::{dropdown} What do all the columns mean?

In the [legacy PDB format](https://www.wwpdb.org/documentation/file-format-content/format33/sect9.html) each field takes up a fixed number of characters. Counting starts at 1. Here are the fields I usually look at.

| Characters | What they tell me | Atom 2 in `1AKI` |
| --- | --- | --- |
| 1–6 | Record type | `ATOM` |
| 7–11 | Atom serial number | `2` |
| 13–16 | Atom name | `CA` |
| 17 | Alternate location | blank |
| 18–20 | Residue name | `LYS` |
| 22 | Chain ID | `A` |
| 23–26 | Residue number | `1` |
| 27 | Insertion code | blank |
| 31–38 | x (Å) | `35.892` |
| 39–46 | y (Å) | `21.073` |
| 47–54 | z (Å) | `-11.427` |
| 55–60 | Occupancy | `1.00` |
| 61–66 | B-factor (Å²) | `21.12` |
| 77–78 | Element | `C` |
:::

:::{dropdown} What are occupancy and B-factor?

**Occupancy** tells us what fraction of a site is occupied by that atom in the model. For example, a side chain might be in two different positions. I might see the same atom listed twice with alternate locations `A` and `B` and occupancies of `0.60` and `0.40`. Those add up to `1.00` for that site. Don't add up all the atoms in the residue!!

The **B-factor** (temperature factor) in a crystal structure gives us an idea of how well localized an atom is. A larger value can reflect motion, disorder or uncertainty in the model. I can't tell how far an atom moved over time just from its B-factor.
:::

## Example with SpyCas9 Ternary Complex

Why bother keeping track of the chain ID? Here's [7Z4J](https://www.rcsb.org/structure/7Z4J). We have a protein, RNA and DNA, but ChimeraX lists **five** chains!

:::::{tab-set}
::::{tab-item} Ribbons

:::{figure} ../../static/images/quickstart-7z4j.png
:width: 100%
:alt: In 7Z4J, chain A is guide RNA, B is Cas9, D is non-target DNA and C and lowercase c are two separate pieces of target DNA.
:align: center

I colored the chains separately in ChimeraX. `C` and `c` are two pieces of the same target DNA strand in this product structure. Yes, capitalization matters!!
:::
::::
::::{tab-item} Atoms with hydrogens

:::{figure} ../../static/images/quickstart-7z4j-atoms.png
:width: 100%
:alt: The same five chains in ChimeraX with modeled hydrogens in white. The protein hides most of the orange target DNA in chain C.
:align: center

Where did all the orange go?? Look closely at the tip of the arrow for chain `C`. Most of that piece of DNA is hidden behind the protein! Switch back to **Ribbons** and see how much easier it is to follow the chain.
:::

ChimeraX added **12,740 hydrogens** in white. Just like the ones on lysine, their positions are estimates. In the log, `addh` also tells me it skipped three sites because neighboring atoms were missing.
::::
:::::

::::{tab-set}
:::{tab-item} Open in ChimeraX

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/rcsb_7z4j0.mp4" type="video/mp4">
    <a href="../../_static/videos/rcsb_7z4j0.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I download <code>7Z4J</code>, open it in ChimeraX and switch to ribbons. Around 28 seconds, look at the chain IDs in the Log panel. The colors in my recording are different from the figure above.</figcaption>
</figure>
:::
:::{tab-item} Zoom in

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/rcsb_7z4j1.mp4" type="video/mp4">
    <a href="../../_static/videos/rcsb_7z4j1.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Here I zoom in on the HNH domain and display the residues within 5 Å of a magnesium ion. In this view, chain <code>C</code> is on the right and chain <code>c</code> is on the left.</figcaption>
</figure>
:::
::::

:::{dropdown} What are those `TER` and `HETATM` lines?

Here are three lines near the end of `7Z4J`.

```text
ATOM  13940  O   GLY B1366     107.771 167.980 118.575  1.00151.76           O
TER   13941      GLY B1366
HETATM13942 MG    MG A 201     108.471 130.166 143.047  1.00124.93          MG
```

`TER` marks the end of the polymer chain, in this case chain B. `HETATM` records use the same coordinate fields as `ATOM`. You'll see them for things like magnesium ions, water and ligands.

Notice `HETATM13942` and `1.00124.93`? I promise I didn't forget a space. The last two numbers are occupancy (`1.00`) and B-factor (`124.93`). This is why splitting a PDB line at every space can get you into trouble.
:::

**More notes** · [RCSB guide to coordinates](https://pdb101.rcsb.org/learn/guide-to-understanding-pdb-data/dealing-with-coordinates) · [ChimeraX](../softwares/chimerax/chimera.md) · [XYZ files](07XYZFiles.md)
