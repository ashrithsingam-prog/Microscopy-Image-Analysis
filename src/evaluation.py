
import numpy as np


def calculate_metrics(ground_truth, prediction):
    """Calculate binary foreground segmentation metrics."""

    ground_truth = np.asarray(ground_truth, dtype=bool)
    prediction = np.asarray(prediction, dtype=bool)

    if ground_truth.shape != prediction.shape:
        raise ValueError("Ground truth and prediction shapes must match.")

    true_positive = np.logical_and(
        ground_truth, prediction
    ).sum()

    false_positive = np.logical_and(
        ~ground_truth, prediction
    ).sum()

    false_negative = np.logical_and(
        ground_truth, ~prediction
    ).sum()

    union = np.logical_or(
        ground_truth, prediction
    ).sum()

    iou = (
        true_positive / union
        if union > 0 else 1.0
    )

    dice_denominator = (
        2 * true_positive + false_positive + false_negative
    )

    dice = (
        2 * true_positive / dice_denominator
        if dice_denominator > 0 else 1.0
    )

    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive > 0 else 0.0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative > 0 else 0.0
    )

    return {
        "IoU": iou,
        "Dice": dice,
        "Precision": precision,
        "Recall": recall
    }
