#!/usr/bin/env python3
"""
Vertical Video Maker - Графический интерфейс
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
import os
import sys
from threading import Thread

# Добавляем текущую директорию в путь
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import config, BackgroundType
from video_creator import VideoCreator
from utils import validate_paths


class VerticalVideoMakerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Vertical Video Maker")
        self.root.geometry("700x600")
        self.root.resizable(False, False)

        self.images_path = tk.StringVar(value=config.INPUT_IMAGES_DIR)
        self.audio_path = tk.StringVar(value=config.INPUT_AUDIO_DIR)
        self.output_path = tk.StringVar(value=config.OUTPUT_DIR)
        self.color_var = tk.StringVar(value=self.rgb_to_hex(config.BACKGROUND_COLOR))

        self.setup_ui()
        validate_paths()
        self.update_color_preview()

    def rgb_to_hex(self, rgb):
        """Конвертирует RGB в HEX формат"""
        return f'#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}'

    def hex_to_rgb(self, hex_color):
        """Конвертирует HEX в RGB формат"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))

    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Title
        title_label = ttk.Label(main_frame, text="Vertical Video Maker",
                                font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=4, pady=(0, 20))

        # Images selection
        ttk.Label(main_frame, text="Изображения:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.images_path, width=40).grid(row=1, column=1, pady=5, columnspan=2)
        ttk.Button(main_frame, text="Обзор", command=self.browse_images, width=10).grid(row=1, column=3, pady=5)

        # Audio selection
        ttk.Label(main_frame, text="Аудио:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.audio_path, width=40).grid(row=2, column=1, pady=5, columnspan=2)
        ttk.Button(main_frame, text="Обзор", command=self.browse_audio, width=10).grid(row=2, column=3, pady=5)

        # Output selection
        ttk.Label(main_frame, text="Выходная папка:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_path, width=40).grid(row=3, column=1, pady=5, columnspan=2)
        ttk.Button(main_frame, text="Обзор", command=self.browse_output, width=10).grid(row=3, column=3, pady=5)

        # Settings frame
        settings_frame = ttk.LabelFrame(main_frame, text="Настройки", padding="10")
        settings_frame.grid(row=4, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=10)

        # Image duration
        ttk.Label(settings_frame, text="Длительность изображения (сек):").grid(row=0, column=0, sticky=tk.W)
        self.duration_var = tk.DoubleVar(value=config.IMAGE_DURATION)
        ttk.Spinbox(settings_frame, from_=1, to=60, increment=0.5,
                    textvariable=self.duration_var, width=10).grid(row=0, column=1, padx=5)

        # Transition duration
        ttk.Label(settings_frame, text="Длительность перехода (сек):").grid(row=1, column=0, sticky=tk.W)
        self.transition_var = tk.DoubleVar(value=config.TRANSITION_DURATION)
        ttk.Spinbox(settings_frame, from_=0, to=5, increment=0.1,
                    textvariable=self.transition_var, width=10).grid(row=1, column=1, padx=5)

        # FPS
        ttk.Label(settings_frame, text="Частота кадров:").grid(row=2, column=0, sticky=tk.W)
        self.fps_var = tk.IntVar(value=config.VIDEO_FPS)
        ttk.Spinbox(settings_frame, from_=24, to=60, increment=1,
                    textvariable=self.fps_var, width=10).grid(row=2, column=1, padx=5)

        # Background type
        ttk.Label(settings_frame, text="Тип фона:").grid(row=0, column=2, sticky=tk.W, padx=(20, 0))
        self.bg_var = tk.StringVar(value=config.BACKGROUND_TYPE.value)
        bg_combo = ttk.Combobox(settings_frame, textvariable=self.bg_var,
                                values=[bg.value for bg in BackgroundType], width=12)
        bg_combo.grid(row=0, column=3, padx=5)
        bg_combo.bind('<<ComboboxSelected>>', self.on_bg_type_change)

        # Color selection
        ttk.Label(settings_frame, text="Цвет фона:").grid(row=1, column=2, sticky=tk.W, padx=(20, 0))
        color_frame = ttk.Frame(settings_frame)
        color_frame.grid(row=1, column=3, sticky=tk.W)

        self.color_preview = tk.Canvas(color_frame, width=20, height=20, bg=self.color_var.get())
        self.color_preview.grid(row=0, column=0, padx=(0, 5))
        ttk.Button(color_frame, text="Выбрать", command=self.choose_color, width=8).grid(row=0, column=1)

        # Audio loop
        self.loop_var = tk.BooleanVar(value=config.AUDIO_LOOP)
        ttk.Checkbutton(settings_frame, text="Зацикливать аудио",
                        variable=self.loop_var).grid(row=2, column=2, columnspan=2, sticky=tk.W, padx=(20, 0))

        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=5, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=10)

        # Create button
        self.create_btn = ttk.Button(main_frame, text="Создать видео", command=self.start_creation)
        self.create_btn.grid(row=6, column=0, columnspan=4, pady=10)

        # Status label
        self.status_var = tk.StringVar(value="Готов к работе")
        status_label = ttk.Label(main_frame, textvariable=self.status_var)
        status_label.grid(row=7, column=0, columnspan=4)

    def on_bg_type_change(self, event):
        """Обновляет доступность выбора цвета при изменении типа фона"""
        if self.bg_var.get() == BackgroundType.COLOR.value:
            self.color_preview.config(state='normal')
        else:
            self.color_preview.config(state='disabled')

    def choose_color(self):
        """Открывает диалог выбора цвета"""
        color = colorchooser.askcolor(initialcolor=self.color_var.get())
        if color[0]:  # Если цвет выбран
            self.color_var.set(color[1])  # HEX значение
            self.update_color_preview()

    def update_color_preview(self):
        """Обновляет preview цвета"""
        self.color_preview.config(bg=self.color_var.get())

    def browse_images(self):
        path = filedialog.askdirectory(initialdir=self.images_path.get())
        if path:
            self.images_path.set(path)

    def browse_audio(self):
        # Определяем начальную директорию
        initial_dir = self.audio_path.get()
        if os.path.isfile(initial_dir):
            initial_dir = os.path.dirname(initial_dir)

        path = filedialog.askopenfilename(
            initialdir=initial_dir,
            filetypes=[("Audio files", "*.mp3 *.wav *.m4a")]
        )
        if path:
            self.audio_path.set(path)

    def browse_output(self):
        path = filedialog.askdirectory(initialdir=self.output_path.get())
        if path:
            self.output_path.set(path)

    def update_config(self):
        config.INPUT_IMAGES_DIR = self.images_path.get()
        config.INPUT_AUDIO_DIR = self.audio_path.get()
        config.OUTPUT_DIR = self.output_path.get()
        config.IMAGE_DURATION = self.duration_var.get()
        config.TRANSITION_DURATION = self.transition_var.get()
        config.VIDEO_FPS = self.fps_var.get()

        # Преобразуем строку в BackgroundType enum
        bg_value = self.bg_var.get()
        for bg_type in BackgroundType:
            if bg_type.value == bg_value:
                config.BACKGROUND_TYPE = bg_type
                break

        # Обновляем цвет фона
        if config.BACKGROUND_TYPE == BackgroundType.COLOR:
            config.BACKGROUND_COLOR = self.hex_to_rgb(self.color_var.get())
        elif config.BACKGROUND_TYPE == BackgroundType.BLACK:
            config.BACKGROUND_COLOR = (0, 0, 0)
        elif config.BACKGROUND_TYPE == BackgroundType.WHITE:
            config.BACKGROUND_COLOR = (255, 255, 255)

        config.AUDIO_LOOP = self.loop_var.get()

        # Создаем директории если не существуют
        # Для изображений - всегда директория
        os.makedirs(config.INPUT_IMAGES_DIR, exist_ok=True)

        # Для аудио - проверяем, это файл или директория
        if os.path.isfile(config.INPUT_AUDIO_DIR):
            # Если это файл, создаем родительскую директорию
            audio_dir = os.path.dirname(config.INPUT_AUDIO_DIR)
            if audio_dir:  # Если есть родительская директория
                os.makedirs(audio_dir, exist_ok=True)
        else:
            # Если это директория
            os.makedirs(config.INPUT_AUDIO_DIR, exist_ok=True)

        # Выходная директория
        os.makedirs(config.OUTPUT_DIR, exist_ok=True)

    def start_creation(self):
        try:
            self.update_config()
            self.create_btn.config(state='disabled')
            self.progress.start()
            self.status_var.set("Создание видео...")

            # Запускаем в отдельном потоке
            thread = Thread(target=self.create_video)
            thread.daemon = True
            thread.start()
        except Exception as e:
            self.creation_error(str(e))

    def create_video(self):
        try:
            creator = VideoCreator()
            output_path = creator.create_video_from_config()

            self.root.after(0, self.creation_success, output_path)
        except Exception as e:
            self.root.after(0, self.creation_error, str(e))

    def creation_success(self, output_path):
        self.progress.stop()
        self.create_btn.config(state='normal')
        self.status_var.set("Видео успешно создано!")
        messagebox.showinfo("Успех", f"Видео создано:\n{output_path}")

    def creation_error(self, error_msg):
        self.progress.stop()
        self.create_btn.config(state='normal')
        self.status_var.set("Ошибка при создании видео")
        messagebox.showerror("Ошибка", f"Ошибка при создании видео:\n{error_msg}")


def main():
    root = tk.Tk()
    app = VerticalVideoMakerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()