import cv2
import random


class DifferenceRegion:
    def __init__(self, x, y, w, h):
        self._x = x
        self._y = y
        self._w = w
        self._h = h
        self._found = False

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @property
    def w(self):
        return self._w

    @property
    def h(self):
        return self._h

    @property
    def found(self):
        return self._found

    @found.setter
    def found(self, value):
        self._found = value

    def contains(self, px, py, tolerance=15):
        return (
            self._x - tolerance <= px <= self._x + self._w + tolerance
            and self._y - tolerance <= py <= self._y + self._h + tolerance
        )


class BaseDifference:
    def apply(self, image, x, y, w, h):
        raise NotImplementedError


class ColourShiftDifference(BaseDifference):
    def apply(self, image, x, y, w, h):
        roi = image[y:y+h, x:x+w]

        roi[:, :, 1] = cv2.add(roi[:, :, 1], random.randint(30, 60))

        image[y:y+h, x:x+w] = roi


class BlurDifference(BaseDifference):
    def apply(self, image, x, y, w, h):
        roi = image[y:y+h, x:x+w]

        blurred = cv2.GaussianBlur(roi, (15, 15), 0)

        image[y:y+h, x:x+w] = blurred


class BrightnessDifference(BaseDifference):
    def apply(self, image, x, y, w, h):
        roi = image[y:y+h, x:x+w]

        roi = cv2.convertScaleAbs(
            roi,
            alpha=1.2,
            beta=25
        )

        image[y:y+h, x:x+w] = roi


class InvertDifference(BaseDifference):
    def apply(self, image, x, y, w, h):
        roi = image[y:y+h, x:x+w]

        image[y:y+h, x:x+w] = cv2.bitwise_not(roi)