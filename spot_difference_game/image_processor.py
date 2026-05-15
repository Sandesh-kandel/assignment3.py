import cv2
import random

from differences import (
    DifferenceRegion,
    ColourShiftDifference,
    BlurDifference,
    BrightnessDifference,
    InvertDifference
)


class ImageProcessor:
    """
    Handles image loading, resizing,
    and difference generation using OpenCV.
    """
    def __init__(self):
        self.original = None
        self.modified = None
        self.differences = []

        self.alteration_types = [
            ColourShiftDifference(),
            BlurDifference(),
            BrightnessDifference(),
            InvertDifference()
        ]

    def load_image(self, path, max_width=500, max_height=500):
        image = cv2.imread(path)

        if image is None:
            raise ValueError("Could not load image")

        image = self.resize_keep_ratio(
            image,
            max_width,
            max_height
        )

        self.original = image
        self.modified = image.copy()

    def resize_keep_ratio(self, image, max_width, max_height):
        h, w = image.shape[:2]

        scale = min(max_width / w, max_height / h)

        new_w = int(w * scale)
        new_h = int(h * scale)

        return cv2.resize(image, (new_w, new_h))

    def generate_differences(self):
        self.modified = self.original.copy()
        self.differences.clear()

        height, width = self.modified.shape[:2]

        attempts = 0

        while len(self.differences) < 5 and attempts < 500:
            attempts += 1

            w = random.randint(40, 80)
            h = random.randint(40, 80)

            x = random.randint(0, width - w)
            y = random.randint(0, height - h)

            if self.check_overlap(x, y, w, h):
                continue

            alteration = random.choice(self.alteration_types)

            alteration.apply(
                self.modified,
                x,
                y,
                w,
                h
            )

            region = DifferenceRegion(x, y, w, h)

            self.differences.append(region)

    def check_overlap(self, x, y, w, h):
        padding = 20

        for diff in self.differences:
            if (
                x < diff.x + diff.w + padding
                and x + w + padding > diff.x
                and y < diff.y + diff.h + padding
                and y + h + padding > diff.y
            ):
                return True

        return False