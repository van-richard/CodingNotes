# Run Jupyter remotely

I want to run [JupyterLab](../00-quickstart/04PythonConda.md) on a compute node and open the notebook in the browser on my laptop. So.... where do I type `jupyter lab`??

In my [Slurm script](slurm.md)!!

I'm using Pete's login address for this example. Check that your computing center allows SSH connections through the login node to **your allocated compute node** and allows port forwarding. If your center already provides Jupyter through a web portal, you can skip all this and use their instructions.

## On the supercomputer

Open a terminal, [log in](ssh-login.md) and check that you have JupyterLab installed **on the cluster**. Here's an example with [Conda](../03-python/python-conda-env.md).

```bash
conda info --base
conda env list
```

I'm assuming I installed Miniforge in `~/miniforge3` and made an environment called `notebooks` with `jupyterlab` installed. Use your own installation path and environment name below. If your center provides Conda through a [module](module-overview.md), use their instructions for activating it in a batch job.

To check my environment, I look for a package named `jupyterlab` in the results of

```bash
conda list -n notebooks '^jupyterlab$'
```

### Make a private folder

Jupyter can print a [login token](https://jupyter-server.readthedocs.io/en/latest/operators/security.html) in the job log. **Keep the logs and the full URL to yourself!!**

```bash
mkdir -m 700 ~/jupyter && cd ~/jupyter
pwd
ls -ld .
```

I'm assuming my home directory is shared with the compute node and I can run this example there. Otherwise, pick a shared working directory approved by your center. If `mkdir` says the folder already exists, pick a new name and run the commands again. Make sure you're in the new folder and the permissions start with `drwx------` before going any further.

### Submit a Jupyter job

Save this as `jupyter.slurm` in that folder. Check the partition, account requirements, login address and resources for your cluster. I'm asking for 30 minutes to try this out.

```{code-block} bash
:caption: jupyter.slurm

#!/bin/bash
#SBATCH --partition=batch
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --output=%j.out
#SBATCH --error=%j.err
#SBATCH --time=00:30:00
#SBATCH --job-name=jupyter

source "$HOME/miniforge3/etc/profile.d/conda.sh" || exit 1
conda activate notebooks || exit 1

node=$(hostname -s)
user=$(whoami)
cluster="pete.hpc.okstate.edu"
port=8969

# Print the command I'll use on my laptop
echo "ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:${port}:127.0.0.1:${port} -J ${user}@${cluster} ${user}@${node}"

# Start JupyterLab on the compute node
jupyter lab --no-browser --ip=127.0.0.1 --port="$port" --ServerApp.port_retries=0
```

```bash
sbatch jupyter.slurm
squeue -u "$USER"
```

Say I get `Submitted batch job 12345`. I'll wait until the job is running (`R`). If it's still pending (`PD`), there's no Jupyter server to connect to yet!

## On your laptop

I use **two terminal tabs**. Keep the first one logged in to the supercomputer and open a new one on your laptop. Don't log in again in that second tab!

| Where I am | What I do |
| --- | --- |
| Tab 1 (supercomputer) | Type `cat 12345.out` to get the `ssh` command. Use **your** job ID! |
| Tab 2 (laptop) | Run that entire command. Follow the login prompts and leave the tab open. |
| Tab 1 (supercomputer) | Type `less 12345.err`. Find the URL starting with `http://127.0.0.1:8969/`. Press `q` to quit `less`. |
| Browser (laptop) | Open the whole URL, including the token Jupyter generated. |

Wait a minute.... why is `127.0.0.1` in that `ssh` command twice??

The first one refers to **my laptop**. The second refers to **my compute node**. The `-L` option connects the two ports through an SSH tunnel. The `-J` option tells SSH to go through the login node to reach the compute node.

And yes, after logging in, tab 2 may just sit there doing absolutely nothing. That's what I want! The `-N` option tells SSH to keep the connection open without starting another shell.

:::{dropdown} It didn't work....

- **No URL yet?** Check `squeue -u "$USER"` and both logs. Jupyter takes a little while to start and often writes ordinary startup messages to `.err`.
- **Conda or Jupyter not found?** Check the paths and environment in your job script. Installing Jupyter on your laptop won't help the compute node find it!
- **SSH says the local port is in use?** Change only the *first* `8969` in the `-L` argument to an unused port, e.g., `8970`. Run the new command on your laptop. Use `8970` in your browser URL too. You can leave the job running.
- **Jupyter says the port is in use on the compute node?** The script disables automatic port changes so the printed tunnel command stays consistent. Check whether the job has ended, change `port` in the script and resubmit once the old job is gone.
- **SSH to the compute node failed?** Check that the job is still running, that you copied the command from the current job and that your computing center supports this connection.
:::

## I'm done.... can I just close the browser?

Save your notebook first! Closing the browser leaves the Slurm job running. In tab 1, check the job ID with `squeue -u "$USER"` and cancel **your Jupyter job** with `scancel 12345`, replacing the example number. If the tunnel in tab 2 is still open, press `Ctrl+C` there.

**More notes** · [JupyterLab and kernels](../03-python/python-conda-jupyter.md) · [Check job status](../01-commandline/commands/squeue.md) · [Cancel a job](../01-commandline/commands/scancel.md)
