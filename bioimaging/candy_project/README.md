# Candy project

One project runs through the whole bioimaging part of the course: **which candy is which, and were the candies placed following a rule?**

Every participant photographs 5 sheets of black paper with candies (M&Ms, picoballas, worms). A special marker sits in one corner of each sheet.

## Notebooks

| Notebook | Topic | Works on |
|---|---|---|
| `01_images_as_arrays` | images as arrays, crop, rotate (marker top left), resize to 1024 × 1024 | own photos |
| `02_filtering` | grayscale, smoothing, edges | own photos |
| `03_thresholding_watershed` | threshold, clean up, label, watershed | own photos |
| `04_napari` | napari: on one photo, click ~15 candies by type and correct their outlines | one own photo |
| `05_cellpose_segmentation` | Cellpose (image size trick), compare with watershed and the corrected mask; **then everyone shares their folder** | own photos |
| `06_features_classification` | regionprops, k-means, random forest, M&M colors, batch effect (PCA by person) | everyone |
| `07_spatial_neighborhoods` | AnnData, kNN graph, neighborhood enrichment (squidpy) | everyone |

Shared settings (folder names, image size, paper size) and helper functions are in `candy_tools.py`.

## Data folder

Every person has their own folder. Photos are always named `<name>_<number>`.

```
data/
├── anna/
│   ├── 1_original/          phone photos, as taken
│   ├── 2_registered/        notebook 1: cropped, rotated, 1024 × 1024   anna_1.png … anna_5.png
│   ├── 3_masks_watershed/   notebook 3                                  anna_1.tif …
│   ├── 4_masks_manual/      notebook 4, ~15 corrected candies           anna_1.tif
│   ├── 4_annotations/       notebook 4, the same ~15 candies clicked    anna_1.csv
│   └── 5_masks_cellpose/    notebook 5                                  anna_1.tif …
├── bea/
│   └── …
└── candy_table.csv          notebook 6: all candies from everyone
```

## When data is shared

Data is shared through this GitHub repository (`git pull`, `git add data/<name>`, `git commit`, `git push`); the notebooks explain each command. `1_original/` is never pushed, because `.gitignore` excludes it.

- **After notebook 1:** participants push `data/<name>/2_registered/`.
- **After notebook 5:** everyone pushes their whole `data/<name>/` folder, then pulls everyone else's. The last cell of notebook 5 checks that every folder is complete.

Participants therefore need git, a clone of the repository, and push access to it. In notebook 5, Cellpose masks are saved without candies that touch the image border.

## Setup

Install [pixi](https://pixi.sh), then in this folder:

```
pixi run lab
```

One environment covers all notebooks. StarDist and ilastik are shown as a demo by the instructor and are not part of the environment.

## Before the course

- `PAPER_SIZE_CM` in `candy_tools.py` must match the real paper (last year: 17 cm).
- `N_COLORS` in notebook 6 = number of M&M colors in the bag.
- Prepare a reference set of complete person folders, so anyone who falls behind (or whose Cellpose run fails) can continue with notebook 6.
