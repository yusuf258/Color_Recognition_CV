# Image Color Recognition | Computer Vision

Computer vision application that identifies the **dominant color name** in any image by computing Euclidean distance against a reference color database.

## Problem Statement
Given an input image, detect and name the **closest matching color** from a predefined palette of named colors using pixel-level RGB analysis and nearest-neighbor matching.

## Dataset
| Attribute | Detail |
|---|---|
| File | `colors.csv` |
| Contents | Named color palette with R, G, B values |
| Input | Any image (JPG/PNG) |
| Output | Closest color name (e.g., "Sunglow") |

## Methodology
1. **Image Loading** — OpenCV image ingestion (BGR → RGB conversion)
2. **Pixel Sampling** — Extract dominant RGB value from clicked/center pixel
3. **Euclidean Distance** — Compute distance between pixel RGB and all colors in `colors.csv`
4. **Nearest Match** — Select color name with minimum Euclidean distance
5. **Visualization** — Annotate image with predicted color name and RGB values

## Results
| Method | Detail |
|---|---|
| **Euclidean Distance** | Nearest-neighbor color matching |
| Example Output | "Sunglow" (yellow-orange tone) |

> No model training required — rule-based nearest neighbor approach using a color reference database.

## Technologies
`Python` · `OpenCV (cv2)` · `Pandas` · `NumPy` · `Matplotlib`

## File Structure
```
10_Color_Recognition_CV/
├── project_notebook.ipynb   # Main notebook
├── colors.csv               # Named color reference database
└── sample_image.jpg         # Example input image
```

## How to Run
```bash
cd 10_Color_Recognition_CV
jupyter notebook project_notebook.ipynb
```
