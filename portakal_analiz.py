
import tkinter as tk
from tkinter import filedialog, messagebox

import cv2
import numpy as np
from PIL import Image, ImageTk


class OrangeAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("Portakal Bozulma Analiz Sistemi")
        self.root.geometry("1100x760")
        self.root.minsize(900, 650)
        self.root.configure(bg="#101827")

        self.image = None
        self.original_photo = None
        self.result_photo = None

        self.create_interface()

    def create_interface(self):
        header = tk.Frame(self.root, bg="#101827")
        header.pack(fill="x", padx=30, pady=22)

        tk.Label(
            header,
            text="Portakal Bozulma Analiz Sistemi",
            font=("Segoe UI", 23, "bold"),
            fg="white",
            bg="#101827"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="OpenCV ile küf, kararma ve kabuk bozulmalarının analizi",
            font=("Segoe UI", 11),
            fg="#94a3b8",
            bg="#101827"
        ).pack(anchor="w", pady=5)

        controls = tk.Frame(self.root, bg="#1e293b")
        controls.pack(fill="x", padx=30, pady=10)

        tk.Button(
            controls,
            text="Portakal Fotoğrafı Seç",
            command=self.select_image,
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 11, "bold"),
            padx=20,
            pady=12,
            cursor="hand2"
        ).pack(side="left", padx=20, pady=12)

        self.analyze_button = tk.Button(
            controls,
            text="Analiz Et",
            command=self.analyze,
            bg="#059669",
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 11, "bold"),
            padx=25,
            pady=12,
            cursor="hand2"
        )
        self.analyze_button.pack(side="left", padx=5)

        images_frame = tk.Frame(self.root, bg="#101827")
        images_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )

        self.original_panel = self.create_panel(
            images_frame,
            "Orijinal Portakal"
        )
        self.original_panel.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8
        )

        self.result_panel = self.create_panel(
            images_frame,
            "Bozulma Analizi"
        )
        self.result_panel.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8
        )

        result_frame = tk.Frame(
            self.root,
            bg="#1e293b"
        )
        result_frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        self.result_label = tk.Label(
            result_frame,
            text="Henüz analiz yapılmadı.",
            font=("Segoe UI", 19, "bold"),
            fg="#34d399",
            bg="#1e293b"
        )
        self.result_label.pack(pady=18)

        tk.Label(
            self.root,
            text="Sonuç, görüntüdeki şüpheli piksel oranıdır; kesin çürüme ölçümü değildir.",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#101827"
        ).pack(pady=(0, 15))

    def create_panel(self, parent, title):
        panel = tk.Frame(parent, bg="#1e293b")

        tk.Label(
            panel,
            text=title,
            font=("Segoe UI", 12, "bold"),
            fg="white",
            bg="#1e293b"
        ).pack(pady=12)

        image_label = tk.Label(
            panel,
            text="Henüz fotoğraf seçilmedi",
            bg="#253247",
            fg="#94a3b8",
            font=("Segoe UI", 11)
        )

        image_label.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=12
        )

        panel.image_label = image_label
        return panel

    def load_image(self, path):
        data = np.fromfile(path, dtype=np.uint8)
        image = cv2.imdecode(data, cv2.IMREAD_COLOR)

        if image is None:
            raise ValueError("Fotoğraf açılamadı.")

        return cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

    def resize_image(self, image, max_size=900):
        height, width = image.shape[:2]

        scale = min(
            1,
            max_size / max(height, width)
        )

        if scale < 1:
            image = cv2.resize(
                image,
                (
                    int(width * scale),
                    int(height * scale)
                ),
                interpolation=cv2.INTER_AREA
            )

        return image

    def show_image(self, image, label):
        preview = Image.fromarray(image)
        preview.thumbnail((480, 430))

        photo = ImageTk.PhotoImage(preview)

        label.configure(
            image=photo,
            text=""
        )
        label.image = photo

        return photo

    def select_image(self):
        path = filedialog.askopenfilename(
            title="Portakal fotoğrafı seç",
            filetypes=[
                ("Görüntüler", "*.jpg *.jpeg *.png *.bmp"),
                ("Tüm dosyalar", "*.*")
            ]
        )

        if not path:
            return

        try:
            self.image = self.load_image(path)

            self.original_photo = self.show_image(
                self.image,
                self.original_panel.image_label
            )

            self.result_panel.image_label.configure(
                image="",
                text="Analiz bekleniyor"
            )
            self.result_panel.image_label.image = None
            self.result_photo = None

            self.result_label.config(
                text="Fotoğraf yüklendi. Analiz edebilirsiniz."
            )

        except Exception as error:
            messagebox.showerror(
                "Fotoğraf Hatası",
                str(error)
            )

    def get_orange_mask(self, image):
        height, width = image.shape[:2]

        bgr = cv2.cvtColor(
            image,
            cv2.COLOR_RGB2BGR
        )

        mask = np.zeros(
            (height, width),
            np.uint8
        )

        background_model = np.zeros(
            (1, 65),
            np.float64
        )

        foreground_model = np.zeros(
            (1, 65),
            np.float64
        )

        margin_x = max(1, int(width * 0.025))
        margin_y = max(1, int(height * 0.025))

        rectangle = (
            margin_x,
            margin_y,
            width - 2 * margin_x,
            height - 2 * margin_y
        )

        cv2.grabCut(
            bgr,
            mask,
            rectangle,
            background_model,
            foreground_model,
            5,
            cv2.GC_INIT_WITH_RECT
        )

        foreground = np.where(
            (mask == cv2.GC_FGD) |
            (mask == cv2.GC_PR_FGD),
            255,
            0
        ).astype(np.uint8)

        kernel = np.ones((7, 7), np.uint8)

        foreground = cv2.morphologyEx(
            foreground,
            cv2.MORPH_CLOSE,
            kernel
        )

        count, labels, stats, _ = cv2.connectedComponentsWithStats(
            foreground,
            8
        )

        if count <= 1:
            raise ValueError(
                "Portakal alanı belirlenemedi."
            )

        largest_area = max(
            stats[1:, cv2.CC_STAT_AREA]
        )

        orange_mask = np.zeros_like(foreground)

        for i in range(1, count):
            area = stats[i, cv2.CC_STAT_AREA]

            if area >= largest_area * 0.03:
                orange_mask[labels == i] = 255

        return orange_mask

    def detect_rotten_regions(self, image, orange_mask):
        hsv = cv2.cvtColor(
            image,
            cv2.COLOR_RGB2HSV
        )

        lab = cv2.cvtColor(
            image,
            cv2.COLOR_RGB2LAB
        )

        hue = hsv[:, :, 0]
        saturation = hsv[:, :, 1]
        value = hsv[:, :, 2]

        lab_a = lab[:, :, 1]
        lab_b = lab[:, :, 2]

        brown_regions = (
            (hue >= 5) &
            (hue <= 25) &
            (saturation >= 35) &
            (value >= 20) &
            (value <= 155)
        )

        green_mold = (
            (hue >= 25) &
            (hue <= 95) &
            (saturation >= 30) &
            (value <= 190)
        )

        dark_regions = (
            (value < 65) &
            (saturation > 20)
        )

        pale_regions = (
            (hue >= 0) &
            (hue <= 100) &
            (saturation < 45) &
            (value < 165) &
            (lab_a < 145)
        )

        candidate = (
            brown_regions |
            green_mold |
            dark_regions |
            pale_regions
        ).astype(np.uint8) * 255

        candidate = cv2.bitwise_and(
            candidate,
            orange_mask
        )

        kernel = np.ones((5, 5), np.uint8)

        candidate = cv2.morphologyEx(
            candidate,
            cv2.MORPH_OPEN,
            kernel
        )

        candidate = cv2.morphologyEx(
            candidate,
            cv2.MORPH_CLOSE,
            kernel
        )

        orange_area = cv2.countNonZero(
            orange_mask
        )

        count, labels, stats, _ = cv2.connectedComponentsWithStats(
            candidate,
            8
        )

        cleaned = np.zeros_like(candidate)

        minimum_area = max(
            12,
            int(orange_area * 0.0003)
        )

        for i in range(1, count):
            area = stats[i, cv2.CC_STAT_AREA]

            if area >= minimum_area:
                cleaned[labels == i] = 255

        return cleaned

    def analyze(self):
        if self.image is None:
            messagebox.showwarning(
                "Uyarı",
                "Önce bir portakal fotoğrafı seçmelisiniz."
            )
            return

        self.analyze_button.config(
            state="disabled"
        )

        self.result_label.config(
            text="Analiz yapılıyor..."
        )

        self.root.update_idletasks()

        try:
            image = self.resize_image(
                self.image
            )

            orange_mask = self.get_orange_mask(
                image
            )

            defect_mask = self.detect_rotten_regions(
                image,
                orange_mask
            )

            orange_pixels = cv2.countNonZero(
                orange_mask
            )

            defect_pixels = cv2.countNonZero(
                defect_mask
            )

            if orange_pixels == 0:
                raise ValueError(
                    "Portakal alanı belirlenemedi."
                )

            percentage = (
                defect_pixels / orange_pixels
            ) * 100

            result = image.copy()

            overlay = np.zeros_like(result)
            overlay[:] = [255, 0, 0]

            highlighted = cv2.addWeighted(
                result,
                0.45,
                overlay,
                0.55,
                0
            )

            result[defect_mask > 0] = (
                highlighted[defect_mask > 0]
            )

            self.result_photo = self.show_image(
                result,
                self.result_panel.image_label
            )

            self.result_label.config(
                text=f"Şüpheli bölge oranı: %{percentage:.2f}"
            )

        except Exception as error:
            messagebox.showerror(
                "Analiz Hatası",
                str(error)
            )

            self.result_label.config(
                text="Analiz sırasında hata oluştu."
            )

        finally:
            self.analyze_button.config(
                state="normal"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = OrangeAnalyzer(root)
    root.mainloop()
