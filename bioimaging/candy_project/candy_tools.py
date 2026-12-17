"""
candy_tools.py

Small helper functions shared by all candy notebooks.
You do not need to read or change this file -- the notebooks explain what each
function does when it is first used.

Every person has their own folder in data/:

    data/
    ├── anna/
    │   ├── 1_original/          phone photos, as taken
    │   ├── 2_registered/        cropped, rotated, 1024 x 1024   anna_1.png ...
    │   ├── 3_masks_watershed/   notebook 3                       anna_1.tif ...
    │   ├── 4_masks_manual/      notebook 4 (one photo)           anna_1.tif
    │   ├── 4_annotations/       notebook 4 (one photo)           anna_1.csv
    │   └── 5_masks_cellpose/    notebook 5                       anna_1.tif ...
    ├── bea/ ...
    └── candy_table.csv          notebook 6, everyone's candies

A photo is always called <name>_<number>, e.g. "anna_3".
"""

import warnings
from pathlib import Path

# Hide technical warnings from the libraries that would only confuse us
warnings.filterwarnings("ignore", message="KMeans is known to have a memory leak")
warnings.filterwarnings("ignore", message="Sparse invariant checks")
warnings.filterwarnings("ignore", message="IProgress not found")
warnings.filterwarnings("ignore", category=SyntaxWarning, module="docrep")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from skimage import io, color, measure, morphology, segmentation, util

# ---------------------------------------------------------------------------
# Settings used by every notebook
# ---------------------------------------------------------------------------

DATA = Path("data")

ORIGINAL = "1_original"
REGISTERED = "2_registered"
WATERSHED = "3_masks_watershed"
MANUAL = "4_masks_manual"
ANNOTATIONS = "4_annotations"
CELLPOSE = "5_masks_cellpose"

CANDY_TABLE = DATA / "candy_table.csv"

IMAGE_SIZE = 1024        # every registered photo is IMAGE_SIZE x IMAGE_SIZE pixels
PAPER_SIZE_CM = 17.0     # side length of the black paper square, in cm
CM_PER_PIXEL = PAPER_SIZE_CM / IMAGE_SIZE

CANDY_TYPES = ["m&m", "picoballa", "worm"]
CANDY_COLORS = {"m&m": "#1f77b4", "picoballa": "#ff7f0e", "worm": "#2ca02c"}


# ---------------------------------------------------------------------------
# Folders and files
# ---------------------------------------------------------------------------

def person_of(photo):
    """'anna_3' -> 'anna'"""
    return photo.rsplit("_", 1)[0]


def folder(name, step):
    """The folder of one person for one step, e.g. folder("anna", REGISTERED) -> data/anna/2_registered"""
    path = DATA / name / step
    path.mkdir(parents=True, exist_ok=True)
    return path


def everyone():
    """Names of all people who have a folder in data/"""
    return sorted(p.name for p in DATA.iterdir() if p.is_dir())


def list_files(directory):
    """All image files in a folder, sorted by name."""
    return sorted(p for p in Path(directory).iterdir()
                  if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".tif", ".tiff"))


def photos_of(name):
    """Names of the registered photos of one person, e.g. ['anna_1', 'anna_2', ...]"""
    return [p.stem for p in list_files(folder(name, REGISTERED))]


def all_photos():
    """Names of the registered photos of everyone."""
    return [photo for name in everyone() for photo in photos_of(name)]


def load_image(path):
    """Read an image file into a numpy array (drops a transparency channel if there is one)."""
    image = io.imread(path)
    if image.ndim == 3 and image.shape[2] == 4:
        image = image[..., :3]
    return image


def save_image(image, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    io.imsave(path, image, check_contrast=False)


def load_photo(photo):
    """The registered photo, e.g. load_photo("anna_1")"""
    return load_image(folder(person_of(photo), REGISTERED) / f"{photo}.png")


def load_mask(step, photo):
    """A mask, e.g. load_mask(CELLPOSE, "anna_1")"""
    return io.imread(folder(person_of(photo), step) / f"{photo}.tif")


def save_mask(mask, step, photo):
    """Save a mask, e.g. save_mask(mask, WATERSHED, "anna_1")"""
    save_image(mask.astype(np.uint16), folder(person_of(photo), step) / f"{photo}.tif")


# ---------------------------------------------------------------------------
# Plotting
# ---------------------------------------------------------------------------

def show(image, title="", grid=False, cmap="gray", size=6):
    """Show one image. grid=True draws pixel coordinates, useful for cropping."""
    fig, ax = plt.subplots(figsize=(size, size))
    ax.imshow(image, cmap=cmap)
    ax.set_title(title)
    if grid:
        ax.grid(True, color="white", alpha=0.5)
        ax.minorticks_on()
    else:
        ax.axis("off")
    plt.show()


def show_side_by_side(images, titles=None, cmap="gray", size=5):
    """Show several images next to each other."""
    titles = titles or [""] * len(images)
    fig, axes = plt.subplots(1, len(images), figsize=(size * len(images), size))
    for ax, image, title in zip(np.atleast_1d(axes), images, titles):
        ax.imshow(image, cmap=cmap)
        ax.set_title(title)
        ax.axis("off")
    plt.tight_layout()
    plt.show()


def outlines(image, mask, thickness=2):
    """The photo with the outline of every candy in the mask drawn in pink."""
    if image.ndim == 2:
        image = color.gray2rgb(image)
    image = util.img_as_float(image[..., :3]).copy()
    edges = segmentation.find_boundaries(mask, mode="inner")
    edges = morphology.dilation(edges, morphology.disk(thickness))
    image[edges] = (1.0, 0.1, 0.6)
    return image


def colored_mask(mask):
    """Give every candy in a mask its own random color."""
    return color.label2rgb(mask, bg_label=0)


def show_examples(table, group_column, n=6, size=1.6):
    """Show n example candies for every group in table[group_column]."""
    groups = sorted(table[group_column].dropna().unique(), key=str)
    fig, axes = plt.subplots(len(groups), n, figsize=(size * n, size * len(groups)), squeeze=False)
    cache = {}
    for row, group in enumerate(groups):
        members = table[table[group_column] == group]
        examples = members.sample(min(n, len(members)), random_state=0)
        for col in range(n):
            ax = axes[row, col]
            ax.set_xticks([])
            ax.set_yticks([])
            if col < len(examples):
                candy = examples.iloc[col]
                if candy["photo"] not in cache:
                    cache[candy["photo"]] = (load_photo(candy["photo"]), load_mask(CELLPOSE, candy["photo"]))
                image, mask = cache[candy["photo"]]
                ax.imshow(_cut_out(image, mask, candy["label"]))
            else:
                ax.axis("off")
            if col == 0:
                ax.set_ylabel(str(group), rotation=0, ha="right", va="center", fontsize=11)
    plt.tight_layout()
    plt.show()


def _cut_out(image, mask, label, margin=5):
    rows, cols = np.where(mask == label)
    r0, r1 = max(rows.min() - margin, 0), rows.max() + margin
    c0, c1 = max(cols.min() - margin, 0), cols.max() + margin
    piece = image[r0:r1, c0:c1].copy()
    piece[mask[r0:r1, c0:c1] != label] = 0
    return piece


# ---------------------------------------------------------------------------
# Comparing segmentations (notebook 5)
# ---------------------------------------------------------------------------

def checked_candies(photo):
    """The hand-corrected mask from napari, keeping only the candies that were clicked
    in notebook 4. All other candies were not checked by hand, so they are set to 0."""
    mask = load_mask(MANUAL, photo)
    clicks = pd.read_csv(folder(person_of(photo), ANNOTATIONS) / f"{photo}.csv")
    clicked = {mask[int(y), int(x)] for x, y in zip(clicks["x"], clicks["y"])} - {0}
    return np.where(np.isin(mask, list(clicked)), mask, 0)


def fraction_found(true_mask, predicted_mask, min_overlap=0.5):
    """Share of the candies in true_mask that were found in predicted_mask.

    A candy counts as found if some predicted object overlaps it well
    (intersection over union of at least min_overlap).
    """
    true_labels = [l for l in np.unique(true_mask) if l != 0]
    found = 0
    for label in true_labels:
        candy = true_mask == label
        overlapping = predicted_mask[candy]
        overlapping = overlapping[overlapping != 0]
        if overlapping.size == 0:
            continue
        best = np.bincount(overlapping).argmax()
        predicted = predicted_mask == best
        iou = (candy & predicted).sum() / (candy | predicted).sum()
        if iou >= min_overlap:
            found += 1
    return found / len(true_labels)


# ---------------------------------------------------------------------------
# Measuring candies (notebook 6)
# ---------------------------------------------------------------------------

def measure_candies(image, mask, photo):
    """One row per candy with its size, shape and color.

    Size is in cm (cm^2 for area). Hue is stored as two numbers (hue_sin, hue_cos)
    because hue is an angle on a color wheel: red sits at both 0 and 1.
    """
    shape = pd.DataFrame(measure.regionprops_table(
        mask,
        properties=["label", "area", "perimeter", "major_axis_length", "minor_axis_length",
                    "eccentricity", "solidity", "centroid"],
        spacing=(CM_PER_PIXEL, CM_PER_PIXEL),
    ))
    shape["circularity"] = 4 * np.pi * shape["area"] / shape["perimeter"] ** 2
    shape["aspect_ratio"] = shape["major_axis_length"] / shape["minor_axis_length"]
    shape = shape.rename(columns={"centroid-0": "y_cm", "centroid-1": "x_cm"})

    rgb = pd.DataFrame(measure.regionprops_table(
        mask, intensity_image=image, properties=["label", "intensity_mean", "intensity_std"]))
    rgb.columns = ["label", "red", "green", "blue", "red_std", "green_std", "blue_std"]
    rgb["color_variation"] = rgb[["red_std", "green_std", "blue_std"]].mean(axis=1)

    hsv = color.rgb2hsv(image)
    angle = hsv[..., 0] * 2 * np.pi
    hue_image = np.stack([np.sin(angle), np.cos(angle), hsv[..., 1]], axis=-1)
    hue = pd.DataFrame(measure.regionprops_table(
        mask, intensity_image=hue_image, properties=["label", "intensity_mean"]))
    hue.columns = ["label", "hue_sin", "hue_cos", "saturation"]

    table = shape.merge(rgb, on="label").merge(hue, on="label")
    table.insert(0, "photo", photo)
    table.insert(1, "person", person_of(photo))
    table.insert(0, "candy_id", table["photo"] + "_" + table["label"].astype(str))
    return table


# ---------------------------------------------------------------------------
# Spatial plots (notebook 7)
# ---------------------------------------------------------------------------

def plot_neighbor_graph(adata, photo, color_column="candy_type", ax=None):
    """Draw the candies of one photo as dots, with lines between neighbors."""
    import seaborn as sns

    in_photo = np.where(adata.obs["photo"] == photo)[0]
    xy = adata.obsm["spatial"]
    graph = adata.obsp["spatial_connectivities"]
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 6))
    for i in in_photo:
        for j in graph[i].indices:
            if j > i:
                ax.plot(xy[[i, j], 0], xy[[i, j], 1], color="lightgray", linewidth=1, zorder=1)
    categories = adata.obs[color_column].cat.categories
    colors = adata.uns.get(f"{color_column}_colors")
    palette = dict(zip(categories, colors)) if colors is not None else None
    sns.scatterplot(x=xy[in_photo, 0], y=xy[in_photo, 1], hue=adata.obs[color_column].iloc[in_photo].values,
                    hue_order=list(categories), palette=palette, s=80, ax=ax, zorder=2)
    ax.set_xlim(0, PAPER_SIZE_CM)
    ax.set_ylim(PAPER_SIZE_CM, 0)   # y goes down, like in an image
    ax.set_aspect("equal")
    ax.set_title(photo)
    ax.set_xlabel("x (cm)")
    ax.set_ylabel("y (cm)")
    return ax
