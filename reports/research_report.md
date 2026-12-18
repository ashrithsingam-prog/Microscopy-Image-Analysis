# Computational Analysis of Fluorescence Microscopy Images

## 1. Abstract

This project investigates computational image-processing techniques for analysing fluorescence microscopy images of U2OS cell nuclei using the BBBC039 dataset. The study explores image preprocessing, Gaussian denoising, nuclear morphology, boundary contrast and automated segmentation.

Otsu thresholding and marker-controlled watershed were evaluated using pixel-level and object-level metrics on 50 validation images. Statistical comparisons were performed using paired Wilcoxon signed-rank tests with Bonferroni correction.

The results show that Otsu achieved slightly better pixel-level overlap, while watershed achieved a higher object-level F1 score.

## 2. Research Objective

The objective is to investigate how computational image-processing methods can extract quantitative information from fluorescence microscopy images.

Specific objectives:
- Explore image preprocessing and normalisation.
- Examine Gaussian denoising.
- Measure nuclear morphological characteristics.
- Compare automated segmentation with reference annotations.
- Evaluate pixel-level and object-level performance.
- Investigate statistical differences between segmentation approaches.

## 3. Dataset

- Dataset: BBBC039
- Source: Broad Bioimage Benchmark Collection, Broad Institute
- Biological sample: U2OS cells
- Image type: Fluorescence microscopy
- Image format: TIFF
- Annotation format: PNG
- Image dimensions: 520 × 696 pixels
- Total dataset images: 200

The dataset contains reference annotations and official training, validation and test partitions.

## 4. Methodology

### 4.1 Image preprocessing
Images were loaded and normalised for computational analysis.

### 4.2 Nuclear morphology
Annotated nuclear regions were examined using area, eccentricity, major axis length and minor axis length.

### 4.3 Gaussian denoising
Gaussian filters with sigma values of 0.8, 1.5 and 2.5 were compared.

### 4.4 Boundary contrast
Boundary and interior fluorescence intensities were compared to study the effects of smoothing.

### 4.5 Automated segmentation
Two approaches were investigated:

- Otsu thresholding: automatic foreground-background thresholding.
- Marker-controlled watershed: distance-transform-based separation of individual foreground regions.

### 4.6 Evaluation metrics
Pixel-level metrics:
- Intersection over Union (IoU)
- Dice coefficient
- Precision
- Recall

Object-level metrics:
- Object precision
- Object recall
- Object F1
- Mean matched IoU

Object matching used an IoU threshold of 0.5.

### 4.7 Statistical analysis
Paired Wilcoxon signed-rank tests compared the two segmentation approaches across 50 validation images. Bonferroni correction was applied to four comparisons, using a significance threshold of 0.05.

## 5. Initial Test-Set Segmentation Results

An initial binary foreground evaluation was conducted on 50 images from the official test partition.

| Metric | Mean | Standard deviation |
|---|---:|---:|
| IoU | 0.9051 | 0.0239 |
| Dice | 0.9500 | 0.0132 |
| Precision | 0.9814 | 0.0083 |
| Recall | 0.9209 | 0.0236 |

These are per-image pixel-level metrics.

The first 10 images in this test partition had previously been explored during development. Therefore, this is not a completely untouched independent test evaluation.

## 6. Validation Results

A separate evaluation was conducted using 50 image-mask pairs from the official validation partition.

### 6.1 Pixel-level comparison

| Metric | Otsu Mean | Watershed Mean |
|---|---:|---:|
| IoU | 86.06% | 85.55% |
| Dice | 90.75% | 90.46% |
| Precision | 94.08% | 94.10% |
| Recall | 87.73% | 87.19% |

Otsu achieved slightly higher mean IoU and Dice. Precision was nearly identical.

### 6.2 Object-level comparison

| Metric | Otsu Mean | Watershed Mean |
|---|---:|---:|
| Object F1 | 73.17% | 83.14% |
| Mean matched IoU | 85.45% | 85.73% |

Watershed achieved a higher object-level F1 score, while matched IoU was similar.

## 7. Statistical Comparison

Paired Wilcoxon signed-rank tests were conducted across the 50 validation images.

| Metric | Mean difference (Watershed − Otsu) | Adjusted p-value |
|---|---:|---:|
| Object F1 | +9.97 percentage points | <0.0001 |
| Matched IoU | +0.29 percentage points | 0.4664 |
| Pixel IoU | −0.51 percentage points | <0.0001 |
| Pixel Dice | −0.28 percentage points | <0.0001 |

Bonferroni correction was applied to the four comparisons.

The results indicate:
- Watershed achieved significantly higher object-level F1.
- Matched IoU did not show a statistically significant difference.
- Otsu achieved significantly higher pixel-level IoU and Dice.

These findings apply to the selected dataset and evaluation settings. They do not establish universal superiority of either method.

## 8. Interpretation and Discussion

The experiments demonstrate that segmentation performance depends on the evaluation objective.

Pixel-level metrics assess overlap between foreground regions, whereas object-level metrics evaluate the identification of individual nuclei.

Otsu performed slightly better in pixel-level overlap, while watershed achieved better object-level detection under the selected matching criterion.

Gaussian filtering experiments also showed that smoothing strength influences measured boundary contrast.

## 9. Limitations

- The Gaussian filtering experiment initially used 10 images.
- The first 10 images in the initial test-set evaluation were previously explored.
- The validation experiment was limited to 50 images.
- Watershed performance depends on marker generation and parameters.
- Object-level evaluation depends on annotation interpretation and the matching threshold.
- Otsu thresholding is a basic global-thresholding baseline.
- The study does not establish biological mechanisms or experimental microscopy performance.
- Results require validation on additional datasets and imaging conditions.

## 10. Future Work

- Evaluate additional denoising methods.
- Investigate alternative thresholding and instance-segmentation methods.
- Improve separation of touching nuclei.
- Evaluate robustness across fluorescence imaging conditions.
- Test on independent microscopy datasets.
- Explore advanced quantitative image-analysis techniques.

## 11. Conclusion

This project establishes a computational workflow for fluorescence microscopy image analysis using BBBC039.

The workflow includes image preprocessing, Gaussian denoising, nuclear morphology measurements, boundary contrast analysis and automated segmentation.

The 50-image validation experiment showed that Otsu and watershed have different strengths. Otsu achieved better pixel-level overlap, while watershed achieved a higher object-level F1 score.

Statistical analysis supported these differences under the selected evaluation conditions.

The project provides a foundation for further study of computational microscopy and quantitative biological image analysis.

## 12. Dataset Reference

Broad Bioimage Benchmark Collection (BBBC039):

https://bbbc.broadinstitute.org/BBBC039
