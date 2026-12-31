#!/bin/bash
#SBATCH --job-name=ala
#SBATCH --time=00:05:00
#SBATCH --output=%j.out

hostname
pwd
grep -n '^O ' ala.xyz
