# Part 1: Python intro

This folder contains introductory Python notebooks.

If you are completely new to Python, follow the steps below exactly.

## 1) Install pixi (one-time setup)

You need a package manager called [**pixi**](https://pixi.sh). It installs Python and all libraries needed by the notebooks. We also use pixi in the later parts of the course.

macOS / Linux:

```bash
curl -fsSL https://pixi.sh/install.sh | sh
```

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -c "irm -useb https://pixi.sh/install.ps1 | iex"
```

After installation, open a **new** terminal and check:

```bash
pixi --version
```

If you see a version number, you are ready.

## 2) Clone the repository from GitHub

If you do not have the files yet, run:

```bash
git clone https://github.com/bionetslab/compbiol.git
```

This creates a local folder named `compbiol`.

## 3) Open a terminal in the cloned repository

Go into the cloned repository and then into `python-intro`:

```bash
cd compbiol
cd python-intro
```

## 4) Install the environment and launch JupyterLab

Run:

```bash
pixi run notebook
```

The first time, this downloads and installs Python and all libraries (this takes a few minutes). After that, JupyterLab starts and a browser tab should open automatically.

There is no separate "activate" step: `pixi run` always uses the environment that belongs to this folder (it lives in a hidden `.pixi` folder here).

Then open notebooks in this order:
1. `1_first_steps.ipynb`
2. `2_data_handling.ipynb`
3. `3_functions_and_classes.ipynb`
4. `4_visualization_with_seaborn.ipynb`
5. `5_reproducible_Python.ipynb`
6. `project_tcga_brca.ipynb`

## 5) Run cells

Inside each notebook:
- Click the first code cell.
- Press **Shift+Enter** to run it.
- Continue cell-by-cell from top to bottom.

## 6) Next session: start again quickly

From the repository root:

```bash
cd python-intro
pixi run notebook
```

## Troubleshooting

### `pixi: command not found`
- Close and reopen the terminal after installing pixi.
- If needed, restart your computer once so shell settings are refreshed.

### Run other commands in the environment
Put `pixi run` in front of the command, for example:

```bash
pixi run python --version
pixi run pytest
```

Or open a shell inside the environment with `pixi shell` (leave it again with `exit`).

### Start over with a fresh environment
From inside `python-intro`, remove the installed environment and reinstall it:

```bash
pixi clean
pixi run notebook
```

### Kernel is not the right one
In JupyterLab, switch kernel to **python-intro**.

### Stop JupyterLab
Back in the terminal, press **Ctrl+C**.
