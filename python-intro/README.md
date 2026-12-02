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

### Make the `pixi` command available

The installer puts `pixi` into a folder called `.pixi/bin` in your home folder and adds that folder to your `PATH` (the list of places where the terminal looks for commands). This change only applies to terminals opened **after** the installation. So either:

- **close the terminal and open a new one** (works on all systems), or
- reload your shell settings in the current terminal:

  macOS (default shell is zsh):

  ```bash
  source ~/.zshrc
  ```

  Linux (default shell is bash):

  ```bash
  source ~/.bashrc
  ```

  On Windows, there is no reload command: open a new PowerShell window.

Then check:

```bash
pixi --version
```

If you see a version number, you are ready. If you get `pixi: command not found`, see [Troubleshooting](#pixi-command-not-found).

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
First close the terminal and open a new one. If `pixi` is still not found, add its folder to your `PATH` yourself.

Find out which shell you use (macOS/Linux):

```bash
echo $SHELL
```

If this ends in `zsh` (macOS default):

```bash
echo 'export PATH="$HOME/.pixi/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

If this ends in `bash` on Linux:

```bash
echo 'export PATH="$HOME/.pixi/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

If this ends in `bash` on macOS (the Terminal app reads `~/.bash_profile`, not `~/.bashrc`):

```bash
echo 'export PATH="$HOME/.pixi/bin:$PATH"' >> ~/.bash_profile
source ~/.bash_profile
```

Windows:
1. Open the Start menu and search for **"Edit environment variables for your account"**.
2. Select the variable **Path** and click **Edit**.
3. Click **New**, enter `%USERPROFILE%\.pixi\bin`, and confirm all windows with **OK**.
4. Open a new PowerShell window.

Then check again with `pixi --version`.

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
