
import tkinter as tk

from elma_analiz import AppleAnalyzer
from muz_analiz import BananaAnalyzer
from portakal_analiz import OrangeAnalyzer
from cilek_analiz import StrawberryAnalyzer


class FruitAnalysisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Akıllı Görüntü İşleme Sistemi")
        self.root.geometry("850x650")
        self.root.minsize(750, 600)
        self.root.configure(bg="#101827")

        self.create_interface()

    def create_interface(self):
        header = tk.Frame(
            self.root,
            bg="#101827"
        )
        header.pack(fill="x", padx=40, pady=(45, 20))

        tk.Label(
            header,
            text="Akıllı Görüntü İşleme Sistemi",
            font=("Segoe UI", 25, "bold"),
            fg="white",
            bg="#101827"
        ).pack(anchor="center")

        tk.Label(
            header,
            text="Klasik görüntü işleme ile meyve bozulma analizi",
            font=("Segoe UI", 12),
            fg="#94a3b8",
            bg="#101827"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Analiz etmek istediğiniz meyveyi seçin",
            font=("Segoe UI", 14, "bold"),
            fg="white",
            bg="#101827"
        ).pack(pady=20)

        menu = tk.Frame(
            self.root,
            bg="#101827"
        )
        menu.pack(
            fill="both",
            expand=True,
            padx=60,
            pady=10
        )

        fruits = [
            ("🍎  Elma Analizi", "#dc2626", AppleAnalyzer),
            ("🍌  Muz Analizi", "#ca8a04", BananaAnalyzer),
            ("🍊  Portakal Analizi", "#ea580c", OrangeAnalyzer),
            ("🍓  Çilek Analizi", "#db2777", StrawberryAnalyzer)
        ]

        for index, (name, color, analyzer) in enumerate(fruits):
            row = index // 2
            column = index % 2

            button = tk.Button(
                menu,
                text=name,
                command=lambda a=analyzer: self.open_analyzer(a),
                bg=color,
                fg="white",
                activebackground=color,
                activeforeground="white",
                relief="flat",
                font=("Segoe UI", 15, "bold"),
                cursor="hand2",
                height=3
            )

            button.grid(
                row=row,
                column=column,
                sticky="nsew",
                padx=12,
                pady=12
            )

        menu.grid_columnconfigure(0, weight=1)
        menu.grid_columnconfigure(1, weight=1)
        menu.grid_rowconfigure(0, weight=1)
        menu.grid_rowconfigure(1, weight=1)

        footer = tk.Label(
            self.root,
            text="OpenCV • NumPy • Pillow • Python",
            font=("Segoe UI", 10),
            fg="#64748b",
            bg="#101827"
        )
        footer.pack(pady=20)

    def open_analyzer(self, analyzer):
        window = tk.Toplevel(self.root)
        analyzer(window)


if __name__ == "__main__":
    root = tk.Tk()
    app = FruitAnalysisApp(root)
    root.mainloop()
