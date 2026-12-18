
from pathlib import Path

import numpy as np
from skimage import io, exposure
from scipy.ndimage import gaussian_filter


def load_fluorescence_image(image_path):
    """Load a fluorescence microscopy image as a NumPy array."""
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = io.imread(image_path)

    if image.ndim != 2:
        raise ValueError("Expected a single-channel 2D fluorescence image.")

    return image


def normalize_image(image):
    """Scale image intensities to the range 0–1."""
    image = np.asarray(image, dtype=np.float32)

    return exposure.rescale_intensity(
        image,
        in_range="image",
        out_range=(0.0, 1.0)
    )


def gaussian_denoise(image, sigma=1.0):
    """Apply Gaussian smoothing to reduce image noise."""
    if sigma <= 0:
        raise ValueError("Sigma must be greater than zero.")

    normalized = normalize_image(image)

    return gaussian_filter(normalized, sigma=sigma)
