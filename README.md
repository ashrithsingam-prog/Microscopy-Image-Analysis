# Computational Analysis of Fluorescence Microscopy Images

A computational microscopy project exploring fluorescence image
processing, nuclear morphology, Gaussian denoising and segmentation.

## Research Objective

To investigate how computational image-processing techniques
can extract quantitative information from fluorescence microscopy images.

## Dataset

- Dataset: BBBC039
- Source: Broad Bioimage Benchmark Collection
- Biological material: U2OS cells
- Image format: TIFF
- Annotation format: PNG

Dataset: https://bbbc.broadinstitute.org/BBBC039

## Methods

1. Image loading and intensity normalisation
2. Ground-truth annotation inspection
3. Nuclear morphology measurements
4. Gaussian filtering
5. Boundary contrast analysis
6. Wilcoxon signed-rank statistical tests
7. Otsu threshold-based segmentation
8. Pixel-level segmentation evaluation

## Segmentation Results

Evaluation sample: 50 images

| Metric | Mean | Standard deviation |
|---|---:|---:|
| IoU | 0.9051 | 0.0239 |
| Dice | 0.9500 | 0.0132 |
| Precision | 0.9814 | 0.0083 |
| Recall | 0.9209 | 0.0236 |

These are binary foreground pixel metrics, not individual
nucleus detection scores. The first 10 images were previously
explored during development.

## Technologies

- Python
- NumPy
- Pandas
- SciPy
- Matplotlib
- scikit-image
- scikit-learn
- Jupyter Notebook

## Limitations

- Otsu thresholding is a basic global thresholding method.
- Pixel-level overlap does not evaluate individual nucleus separation.
- Boundary contrast is an exploratory measurement.
- The first 10 evaluation images were previously explored.

## Future Work

- Instance segmentation
- Watershed-based separation
- Alternative denoising methods
- Independent dataset evaluation

## Research Context

An independent computational study developed to build
foundations in fluorescence microscopy image analysis
and quantitative biological imaging.
