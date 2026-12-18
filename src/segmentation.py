
import numpy as np

from skimage.morphology import (
    remove_small_objects,
    closing,
    disk
)

from skimage.segmentation import watershed
from skimage.feature import peak_local_max
from scipy import ndimage as ndi


def otsu_segmentation(image, min_object_size=30):
    """Segment foreground pixels using Otsu thresholding."""
    image = np.asarray(image, dtype=np.float32)

    threshold = threshold_otsu(image)
    prediction = image > threshold

    prediction = remove_small_objects(
        prediction,
        max_size=min_object_size
    )

    prediction = binary_closing(prediction, footprint=disk(2))

    return prediction, threshold


def watershed_segmentation(image, min_distance=10):
    """Separate touching foreground objects using watershed."""
    prediction, threshold = otsu_segmentation(image)

    distance = ndi.distance_transform_edt(prediction)

    coordinates = peak_local_max(
        distance,
        min_distance=min_distance,
        labels=prediction
    )

    markers = np.zeros(distance.shape, dtype=np.int32)

    for index, coordinate in enumerate(coordinates, start=1):
        markers[tuple(coordinate)] = index

    markers = ndi.label(markers > 0)[0]

    labels = watershed(
        -distance,
        markers,
        mask=prediction
    )

    return labels, threshold
