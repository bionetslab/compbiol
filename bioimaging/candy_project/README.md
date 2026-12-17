# Candy project

One project runs through the whole bioimaging part of the course: **which candy is which, and were the candies placed following a rule?**

Every participant photographs 5 sheets of black paper with candies (M&Ms, picoballas, worms). A special marker sits in one corner of each sheet.

## Notebooks

| Notebook | Topic | Works on |
|---|---|---|
| `01_images_as_arrays` | images as arrays, crop, rotate (marker top left), resize to 1024 × 1024 | own photos |
| `02_filtering` | grayscale, smoothing, edges | own photos |
| `02b_adaptive_thresholding` | uneven lighting: global vs. adaptive threshold, local contrast (CLAHE), does Cellpose care? | `aleix_1` |
| `03_thresholding_watershed` | threshold, clean up, label, watershed | own photos |
| `04_napari` | napari: on one photo, click ~15 candies by type and correct their outlines | one own photo |
| `05_cellpose_segmentation` | Cellpose (image size trick), compare with watershed and the corrected mask, remove border candies; **then everyone downloads the class data** | own photos |
| `06_features_classification` | regionprops, k-means, random forest trained on your own clicks, M&M colors, batch effect (PCA by person) | everyone |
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

- **After notebook 1:** participants hand in `data/<name>/2_registered/` (their registered photos). `1_original/` is never shared, because `.gitignore` excludes it.
- **After notebook 5:** participants upload nothing. The instructor has already run Cellpose (224 px, then `clear_border`, as in notebook 5) on everyone's registered photos and packed `2_registered/` and `5_masks_cellpose/` of every person into `candy_class_data.zip`. Participants download it once, unzip it and copy the person folders into their `data/`. The last cell of notebook 5 checks that every folder is complete.

Napari clicks (`4_annotations/`) are not shared: in notebook 6 every participant trains the random forest on their own ~15 clicks and applies it to everyone's candies.

To rebuild the zip, run the segmentation loop of notebook 5 for every person in `everyone()`, then zip `data/<name>/2_registered` and `data/<name>/5_masks_cellpose` for all names.

## Setup

Install [pixi](https://pixi.sh), then in this folder:

```
pixi run lab
```

One environment covers all notebooks. StarDist and ilastik are shown as a demo by the instructor and are not part of the environment.

## Before the course

- `PAPER_SIZE_CM` in `candy_tools.py` must match the real paper (last year: 17 cm).
- `N_COLORS` in notebook 6 = number of M&M colors in the bag.
- After notebook 1: collect everyone's registered photos, build `candy_class_data.zip` and put it on the course page. It also lets anyone who falls behind (or whose Cellpose run fails) continue with notebook 6.
