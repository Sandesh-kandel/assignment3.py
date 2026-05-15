import tkinter as tk
from tkinter import filedialog, messagebox

from PIL import Image, ImageTk
import cv2

from image_processor import ImageProcessor
from game_manager import GameManager


class GameGUI:
    def __init__(self, root):
        self.root = root

        self.root.title("Spot The Difference")
        self.root.geometry("1200x700")

        self.processor = ImageProcessor()
        self.manager = GameManager()

        self.setup_ui()

    def setup_ui(self):
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)

        self.load_btn = tk.Button(
            top_frame,
            text="Load Image",
            font=("Arial", 14),
            command=self.load_image
        )

        self.status_label = tk.Label(
            self.root,
            text="Load an image to begin.",
            font=("Arial", 12),
            fg="blue"
        )

        self.status_label.pack(pady=5)


        self.load_btn.pack(side="left", padx=10)

        self.reveal_btn = tk.Button(
            top_frame,
            text="Reveal Remaining",
            font=("Arial", 14),
            command=self.reveal_remaining
        )

        self.reveal_btn.pack(side="left", padx=10)

        self.remaining_label = tk.Label(
            top_frame,
            text="Remaining: 5",
            font=("Arial", 14)
        )

        self.remaining_label.pack(side="left", padx=20)

        self.mistake_label = tk.Label(
            top_frame,
            text="Mistakes: 0 / 3",
            font=("Arial", 14),
            fg="red"
        )

        self.mistake_label.pack(side="left", padx=20)

        image_frame = tk.Frame(self.root)
        image_frame.pack()

        self.original_label = tk.Label(image_frame)
        self.original_label.pack(side="left", padx=10)

        self.modified_label = tk.Label(image_frame)
        self.modified_label.pack(side="right", padx=10)

        self.modified_label.bind(
            "<Button-1>",
            self.on_click
        )

    def load_image(self):
        path = filedialog.askopenfilename(
            filetypes=[
                ("Images", "*.jpg *.png *.bmp")
            ]
        )

        if not path:
            return

        self.manager.reset_game()

        self.processor.load_image(path)

        self.processor.generate_differences()

        self.update_labels()

        self.display_images()

    def cv_to_tk(self, image):
        rgb = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

        pil_image = Image.fromarray(rgb)

        return ImageTk.PhotoImage(pil_image)

    def display_images(self):
        self.tk_original = self.cv_to_tk(
            self.processor.original
        )

        self.tk_modified = self.cv_to_tk(
            self.processor.modified
        )

        self.original_label.config(
            image=self.tk_original
        )

        self.modified_label.config(
            image=self.tk_modified
        )

    def on_click(self, event):
        if self.manager.game_over:
            return

        x = event.x
        y = event.y

        correct = False

        for diff in self.processor.differences:
            if not diff.found and diff.contains(x, y):
                diff.found = True

                self.manager.found_difference()

                self.draw_circle(
                    diff,
                    (0, 0, 255)
                )

                correct = True
                break

        if not correct:
            self.manager.add_mistake()

            if self.manager.game_over:
                messagebox.showwarning(
                    "Game Over",
                    "You made 3 mistakes!"
                )

        self.update_labels()

        if self.manager.completed():
            messagebox.showinfo(
                "Congratulations",
                "You found all 5 differences!"
            )

    def draw_circle(self, diff, color):
        center = (
            diff.x + diff.w // 2,
            diff.y + diff.h // 2
        )

        radius = max(diff.w, diff.h) // 2

        cv2.circle(
            self.processor.original,
            center,
            radius,
            color,
            3
        )

        cv2.circle(
            self.processor.modified,
            center,
            radius,
            color,
            3
        )

        self.display_images()

    def reveal_remaining(self):
        for diff in self.processor.differences:
            if not diff.found:
                diff.found = True

                self.draw_circle(
                    diff,
                    (255, 0, 0)
                )

        self.manager.remaining = 0

        self.update_labels()

    def update_labels(self):
        self.remaining_label.config(
            text=f"Remaining: {self.manager.remaining}"
        )

        self.mistake_label.config(
            text=f"Mistakes: {self.manager.mistakes} / 3"
        )